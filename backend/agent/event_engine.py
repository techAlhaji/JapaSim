from __future__ import annotations

import hashlib
import random
from typing import Dict, List, Optional, Sequence, Tuple

from agent.schemas import (
    ActiveRecurringEffect,
    ChoiceOption,
    PathwayType,
    SeverityType,
    ShockEvent,
    SimulationState,
)
from data.currencies import round_currency_amount
from data.realism_schemas import ScenarioCandidate, ScenarioChoice
from data.scenarios import SCENARIOS_BY_DESTINATION, SCENARIOS_BY_ID

# Configurable simulation weights for likelihood classes.
# IMPORTANT: These are simulation pacing weights, NOT real-world statistical probabilities.
LIKELIHOOD_WEIGHTS: Dict[str, float] = {
    "common": 3.0,
    "conditional": 1.8,
    "exceptional": 0.7,
}

# Category priority for stable monthly event presentation order
_CATEGORY_ORDER: Dict[str, int] = {
    "administrative": 1,
    "financial": 2,
    "employment_education": 3,
    "social_personal": 4,
    "positive_opportunity": 5,
}

_DISPLAY_CATEGORY_MAP: Dict[str, str] = {
    "administrative": "Visa & Bureaucracy",
    "financial": "Housing & Bills",
    "employment_education": "Work & Hustle",
    "social_personal": "Social & Survival",
    "positive_opportunity": "Work & Hustle",
}

_SEVERITY_TO_SHOCK: Dict[str, SeverityType] = {
    "low": "moderate",
    "moderate": "moderate",
    "high": "high",
    "critical": "critical",
}


def derive_simulation_seed(
    destination_id: str,
    pathway: PathwayType,
    starting_naira: float,
    explicit_seed: Optional[int] = None,
) -> int:
    """Return a deterministic integer seed for reproducible multi-event scheduling."""
    if explicit_seed is not None:
        return int(explicit_seed)
    raw = f"japasim:{destination_id.lower()}:{pathway}:{int(round(starting_naira))}"
    digest = hashlib.sha256(raw.encode("utf-8")).hexdigest()
    return int(digest[:12], 16)


def build_initial_state_flags(pathway: PathwayType, destination_id: str) -> List[str]:
    """
    Build pathway- and destination-accurate initial lifecycle flags so students,
    job hunters, and employed newcomers only receive eligible scenarios.
    """
    flags: List[str] = [
        "private_tenancy_search",
        "needs_healthcare_setup",
        "commutes_daily",
        "has_diaspora_family_ties",
        "initial_household_setup",
        "tenant_pays_utilities",
        "pending_residence_permit",
        "unplanned_medical_or_dental",
    ]
    if pathway == "student":
        flags.extend(["enrolled_student", "student_employed_term_time"])
        if destination_id == "berlin":
            flags.append("has_blocked_account")
    elif pathway == "job_hunter":
        flags.extend(["active_job_search", "unemployed_job_hunter", "casual_employment"])
        if destination_id == "berlin":
            flags.append("has_blocked_account")
    else:  # relocating_with_job
        flags.extend(
            [
                "active_payroll",
                "first_local_payslip",
                "pending_tax_registration",
                "has_work_authorization",
            ]
        )

    if destination_id == "houston":
        flags.append("commutes_outside_transit_core")

    return flags


def get_effective_flags(state: SimulationState) -> set[str]:
    """
    Compute the active state flags for the current simulation month without
    mutating state directly. Ensures pathway separation and realistic progression.
    """
    flags = set(state.state_flags)

    # Dynamic lifecycle milestones derived from current month & pathway
    if state.month >= 2:
        flags.add("has_private_tenancy")
        if state.city_id == "berlin":
            flags.add("anmeldung_completed")
        if state.city_id == "dubai":
            flags.add("has_ejari")
        if state.city_id == "kigali":
            flags.add("residence_permit_approved")

    if state.month >= 3 and state.monthly_income_local > 0:
        if state.pathway in ("relocating_with_job", "student"):
            flags.add("paye_tax_paid")
            flags.add("active_payroll")

    if state.month >= 6 and state.pathway == "relocating_with_job":
        flags.add("merit_or_pr_milestone")

    if state.month >= 7 and state.pathway == "student":
        flags.add("pre_graduation_opt_window")
        flags.add("merit_or_pr_milestone")

    if state.month >= 9:
        flags.add("tax_year_end")
        flags.add("tax_return_filed")
        flags.add("eligible_tax_credit_band")

    return flags


def get_calendar_month(start_calendar_month: int, simulation_month: int) -> int:
    """Map simulation month (1..12) to calendar month (1..12)."""
    return ((start_calendar_month - 1) + (simulation_month - 1)) % 12 + 1


def is_scenario_eligible(
    scenario: ScenarioCandidate,
    *,
    destination_id: str,
    pathway: PathwayType,
    month: int,
    calendar_month: int,
    active_flags: set[str],
    resolved_event_ids: set[str],
    event_occurrences: Dict[str, int],
    already_scheduled_ids: set[str],
) -> bool:
    """
    Strictly evaluate all typed TriggerSpec, pathway, occurrence, prerequisite,
    and mutual-exclusion rules for a scenario candidate.
    """
    if scenario.destination_id != destination_id:
        return False

    if pathway not in scenario.affected_pathways:
        return False

    trig = scenario.trigger_conditions
    if trig.pathway_overrides and pathway not in trig.pathway_overrides:
        return False

    if not (trig.min_month <= month <= trig.max_month):
        return False

    if trig.calendar_months and calendar_month not in trig.calendar_months:
        return False

    if trig.required_flags and not set(trig.required_flags).issubset(active_flags):
        return False

    if trig.excluded_flags and (set(trig.excluded_flags) & active_flags):
        return False

    if scenario.prerequisite_ids and not set(scenario.prerequisite_ids).issubset(resolved_event_ids):
        return False

    if event_occurrences.get(scenario.id, 0) >= scenario.max_occurrences:
        return False

    if scenario.id in already_scheduled_ids:
        return False

    if scenario.max_occurrences == 1 and scenario.id in resolved_event_ids:
        return False

    if scenario.mutually_exclusive_with:
        excluded_set = set(scenario.mutually_exclusive_with)
        if excluded_set & (resolved_event_ids | already_scheduled_ids):
            return False

    return True


def select_scenarios_for_month(
    state: SimulationState,
    *,
    candidates: Optional[Sequence[ScenarioCandidate]] = None,
    max_events: Optional[int] = None,
) -> List[ScenarioCandidate]:
    """
    Deterministically select 0..max_events country-specific scenarios for the current month.
    - Honors queued follow-up scenarios first (when eligible).
    - Enforces category diversity and caps simultaneous high/critical severity events.
    - Uses a local reproducible PRNG seeded from simulation_seed + month + history length.
    - Returns [] cleanly when no scenarios are eligible (never manufactures fake events).
    """
    limit = state.max_events_per_month if max_events is None else max_events
    if limit <= 0:
        return []

    pool = list(
        SCENARIOS_BY_DESTINATION.get(state.city_id, [])
        if candidates is None
        else candidates
    )
    if not pool:
        return []

    active_flags = get_effective_flags(state)
    resolved_set = set(state.resolved_event_ids)
    cal_month = get_calendar_month(state.start_calendar_month, state.month)

    rng = random.Random(
        f"{state.simulation_seed}:{state.city_id}:{state.pathway}:{state.month}:{len(state.resolved_event_ids)}"
    )

    selected: List[ScenarioCandidate] = []
    scheduled_ids: set[str] = set()
    used_categories: set[str] = set()
    high_or_critical_count = 0
    critical_count = 0

    def _can_add(cand: ScenarioCandidate) -> bool:
        if not is_scenario_eligible(
            cand,
            destination_id=state.city_id,
            pathway=state.pathway,
            month=state.month,
            calendar_month=cal_month,
            active_flags=active_flags,
            resolved_event_ids=resolved_set,
            event_occurrences=state.event_occurrences,
            already_scheduled_ids=scheduled_ids,
        ):
            return False
        if cand.severity == "critical" and critical_count >= 1:
            return False
        if cand.severity in ("high", "critical") and high_or_critical_count >= 2:
            return False
        # Also verify no already-selected event marks this candidate mutually exclusive
        for existing in selected:
            if cand.id in existing.mutually_exclusive_with:
                return False
        return True

    def _commit(cand: ScenarioCandidate) -> None:
        nonlocal high_or_critical_count, critical_count
        selected.append(cand)
        scheduled_ids.add(cand.id)
        used_categories.add(cand.category)
        if cand.severity == "critical":
            critical_count += 1
            high_or_critical_count += 1
        elif cand.severity == "high":
            high_or_critical_count += 1

    # 1. Prioritize eligible queued follow-ups first
    pool_by_id = {c.id: c for c in pool}
    for fup_id in state.pending_follow_up_ids:
        if len(selected) >= limit:
            break
        cand = pool_by_id.get(fup_id)
        if cand is not None and _can_add(cand):
            _commit(cand)

    # 2. Deterministically fill remaining slots using likelihood weights + category diversity
    while len(selected) < limit:
        eligible = [c for c in pool if _can_add(c)]
        if not eligible:
            break

        # Prefer categories not yet represented this month when available
        diverse = [c for c in eligible if c.category not in used_categories]
        pick_pool = diverse if diverse else eligible

        weights = [LIKELIHOOD_WEIGHTS.get(c.likelihood_class, 1.0) for c in pick_pool]
        chosen = rng.choices(pick_pool, weights=weights, k=1)[0]
        _commit(chosen)

    # 3. Stable presentation order within the month
    selected.sort(key=lambda s: (_CATEGORY_ORDER.get(s.category, 99), s.id))
    return selected


def compute_percentage_amount(
    percentage_delta: float,
    percentage_base: str,
    state: SimulationState,
) -> float:
    """Calculate a deterministic monetary amount from an explicit Stage 7A percentage_base."""
    rate = percentage_delta / 100.0
    if percentage_base == "gross_monthly_income":
        base_val = state.monthly_income_local
    elif percentage_base == "net_monthly_income":
        base_val = state.monthly_income_local
    elif percentage_base == "monthly_burn":
        base_val = state.monthly_burn_local
    elif percentage_base == "taxable_spending":
        # Non-rent taxable retail/grocery/utility portion (~35% of monthly burn)
        base_val = state.monthly_burn_local * 0.35
    elif percentage_base == "upfront_costs":
        base_val = state.upfront_cost_local
    elif percentage_base == "fx_transfer_amount":
        base_val = state.monthly_burn_local * 0.25
    else:
        raise ValueError(f"Unsupported percentage_base: {percentage_base!r}")

    return round_currency_amount(base_val * rate, state.currency_code)


def _baseline_magnitude_local(scenario: ScenarioCandidate, state: SimulationState) -> float:
    """
    Compute deterministic base magnitude in destination currency for a ScenarioCandidate.
    - Uses verified official figures when present.
    - Uses explicit percentage_base when effect_type == 'percentage_change'.
    - Uses deterministic burn-scaled ratios when cost_status == 'research_pending'.
    - Returns 0.0 for 'non_financial' scenarios.
    """
    fe = scenario.financial_effect
    curr = state.currency_code

    if fe.effect_type == "non_financial":
        return 0.0

    if fe.effect_type == "percentage_change":
        pct = fe.percentage_delta if fe.percentage_delta is not None else 15.0
        return compute_percentage_amount(pct, fe.percentage_base or "monthly_burn", state)

    if fe.cost_status == "verified_official" and fe.amount_min is not None:
        if fe.amount_max is not None:
            mid = (fe.amount_min + fe.amount_max) / 2.0
            return round_currency_amount(mid, curr)
        return round_currency_amount(fe.amount_min, curr)

    # Deterministic burn-ratio calibration for research_pending market items
    burn = state.monthly_burn_local
    if fe.effect_type == "recurring_income":
        ratio = 0.28 if scenario.category == "positive_opportunity" else 0.16
    elif fe.effect_type == "one_time_income":
        ratio = 0.35
    elif fe.effect_type == "recurring_expense":
        ratio = 0.12 if scenario.severity in ("low", "moderate") else 0.18
    else:  # one_time_expense
        severity_ratios = {"low": 0.10, "moderate": 0.20, "high": 0.30, "critical": 0.42}
        ratio = severity_ratios.get(scenario.severity, 0.20)

    return round_currency_amount(burn * ratio, curr)


def _choice_stress_delta(choice: ScenarioChoice, scenario: ScenarioCandidate) -> int:
    """Map choice stress direction + scenario stress intensity to a bounded integer delta."""
    intensity_map = {"low": 5, "moderate": 10, "high": 16}
    mag = intensity_map.get(scenario.stress_effect.intensity, 10)
    if choice.stress_direction == "decrease":
        return -mag
    if choice.stress_direction == "increase":
        return mag
    return 0


def _is_deposit_scenario(scenario: ScenarioCandidate) -> bool:
    lower_id = scenario.id.lower()
    return any(tok in lower_id for tok in ("deposit", "kaution", "bond", "dewa_deposit"))


def materialize_scenario_event(
    scenario: ScenarioCandidate,
    state: SimulationState,
) -> ShockEvent:
    """
    Deterministically convert a Stage 7A ScenarioCandidate into a playable ShockEvent
    with exact currency-rounded ChoiceOptions, preserving non-financial and recurring semantics.
    """
    curr = state.currency_code
    base_mag = _baseline_magnitude_local(scenario, state)
    is_deposit = _is_deposit_scenario(scenario)
    rec_months = scenario.recurring_effect.months_affected

    # Multipliers across choices (A/B/C) so options create genuine trade-offs
    choice_scales = {"A": 1.0, "B": 0.6, "C": 0.35}
    choices: List[ChoiceOption] = []

    for ch in scenario.available_choices:
        scale = choice_scales.get(ch.id, 1.0)
        eff = ch.financial_effect_type
        cost_delta = 0.0
        rec_income_delta = 0.0
        rec_expense_delta = 0.0
        choice_rec_months: Optional[int] = None
        choice_is_deposit = False

        if eff == "non_financial":
            cost_delta = 0.0
        elif eff == "one_time_expense":
            cost_delta = -round_currency_amount(base_mag * scale, curr)
            choice_is_deposit = is_deposit and ch.id == "A"
        elif eff == "one_time_income":
            cost_delta = round_currency_amount(base_mag * scale, curr)
        elif eff == "recurring_expense":
            rec_expense_delta = round_currency_amount(
                max(0.0, base_mag * (0.45 if scenario.financial_effect.effect_type == "one_time_expense" else scale)),
                curr,
            )
            choice_rec_months = rec_months
        elif eff == "recurring_income":
            rec_income_delta = round_currency_amount(
                max(0.0, base_mag * (1.0 if ch.id == "A" else 0.75)),
                curr,
            )
            choice_rec_months = rec_months
        elif eff == "percentage_change":
            # Negative impact for taxes/fees unless explicitly positive opportunity
            sign = 1.0 if scenario.category == "positive_opportunity" else -1.0
            cost_delta = round_currency_amount(sign * base_mag * scale, curr)

        stress_delta = _choice_stress_delta(ch, scenario)

        choices.append(
            ChoiceOption(
                id=ch.id,
                label=ch.label,
                description=ch.summary,
                cost_delta=cost_delta,
                recurring_income_delta=rec_income_delta,
                recurring_expense_delta=rec_expense_delta,
                recurring_months=choice_rec_months,
                is_refundable_deposit=choice_is_deposit,
                stress_delta=stress_delta,
                outcome_note=f"{ch.label}: {ch.summary}",
                follow_up_ids=list(ch.follow_up_ids),
                triggers_flag=ch.triggers_flag,
            )
        )

    authorities = ", ".join(sorted({r.authority for r in scenario.source_references}))
    brain_ctx = (
        f"Country Realism • {state.city_name}, {state.country} • "
        f"{scenario.category.replace('_', ' ').title()} ({scenario.likelihood_class}) • Ref: {authorities}"
    )

    return ShockEvent(
        event_id=scenario.id,
        month=state.month,
        title=scenario.title,
        category=_DISPLAY_CATEGORY_MAP.get(scenario.category, "Social & Survival"),
        severity=_SEVERITY_TO_SHOCK.get(scenario.severity, "moderate"),
        narrative=scenario.description,
        agent_brain_context=brain_ctx,
        choices=choices,
        source_authorities=[r.authority for r in scenario.source_references],
    )


def apply_active_recurring_effects(state: SimulationState) -> Tuple[float, float, List[ActiveRecurringEffect]]:
    """
    Compute net recurring income and recurring expense from effects active in `state.month`
    (started in an earlier month or explicitly active for this cycle, excluding expired ones).
    Returns (extra_income_local, extra_expense_local, still_active_effects).
    """
    extra_income = 0.0
    extra_expense = 0.0
    updated: List[ActiveRecurringEffect] = []

    for eff in state.active_recurring_effects:
        if not eff.active:
            continue
        if eff.end_month is not None and state.month > eff.end_month:
            # Expired prior to this month
            continue
        # Only apply effects whose start_month <= state.month
        if eff.start_month <= state.month:
            if eff.effect_type == "recurring_income":
                extra_income += eff.amount_local
            elif eff.effect_type == "recurring_expense":
                extra_expense += eff.amount_local
        updated.append(eff)

    return (
        round_currency_amount(extra_income, state.currency_code),
        round_currency_amount(extra_expense, state.currency_code),
        updated,
    )


def register_choice_consequences(
    state: SimulationState,
    event: ShockEvent,
    selected: ChoiceOption,
) -> None:
    """
    Register non-retroactive recurring effects, state flags, refundable deposits,
    occurrence counters, and validated follow-up event IDs (preventing circular loops).
    """
    if event.event_id:
        state.event_occurrences[event.event_id] = state.event_occurrences.get(event.event_id, 0) + 1
        if event.event_id not in state.resolved_event_ids:
            state.resolved_event_ids.append(event.event_id)
        if event.event_id in state.pending_follow_up_ids:
            state.pending_follow_up_ids = [
                fid for fid in state.pending_follow_up_ids if fid != event.event_id
            ]

    if selected.is_refundable_deposit and selected.cost_delta < 0:
        state.refundable_deposits_local = round_currency_amount(
            state.refundable_deposits_local + abs(selected.cost_delta),
            state.currency_code,
        )

    if selected.triggers_flag and selected.triggers_flag not in state.state_flags:
        state.state_flags.append(selected.triggers_flag)

    # Register newly triggered recurring effects starting NEXT month (never retroactive!)
    # Exception: permanent recurring_income_delta continues to update monthly_income_local directly
    # when recurring_months is None, preserving Stage 3-6 compatibility.
    if selected.recurring_income_delta > 0 and selected.recurring_months is not None:
        eff_id = f"rec_inc:{event.event_id or event.title}:{state.month}:{selected.id}"
        if not any(e.id == eff_id for e in state.active_recurring_effects):
            state.active_recurring_effects.append(
                ActiveRecurringEffect(
                    id=eff_id,
                    source_event_id=event.event_id or event.title,
                    label=f"{event.title} ({selected.label})",
                    effect_type="recurring_income",
                    amount_local=round_currency_amount(selected.recurring_income_delta, state.currency_code),
                    start_month=state.month + 1,
                    end_month=min(12, state.month + selected.recurring_months),
                )
            )

    if selected.recurring_expense_delta > 0:
        eff_id = f"rec_exp:{event.event_id or event.title}:{state.month}:{selected.id}"
        if not any(e.id == eff_id for e in state.active_recurring_effects):
            end_m = (
                min(12, state.month + selected.recurring_months)
                if selected.recurring_months is not None
                else None
            )
            state.active_recurring_effects.append(
                ActiveRecurringEffect(
                    id=eff_id,
                    source_event_id=event.event_id or event.title,
                    label=f"{event.title} ({selected.label})",
                    effect_type="recurring_expense",
                    amount_local=round_currency_amount(selected.recurring_expense_delta, state.currency_code),
                    start_month=state.month + 1,
                    end_month=end_m,
                )
            )

    # Queue follow-ups from both choice-specific follow_up_ids and scenario follow_up_conditions
    # while preventing circular chains, unknown IDs, and duplicate queueing.
    candidate_follow_ups: List[str] = list(selected.follow_up_ids)
    if event.event_id and event.event_id in SCENARIOS_BY_ID:
        for fid in SCENARIOS_BY_ID[event.event_id].follow_up_conditions:
            if fid not in candidate_follow_ups:
                candidate_follow_ups.append(fid)

    for fid in candidate_follow_ups:
        if fid not in SCENARIOS_BY_ID:
            continue
        if fid == event.event_id:
            continue
        if fid in state.resolved_event_ids:
            continue
        if fid not in state.pending_follow_up_ids:
            state.pending_follow_up_ids.append(fid)
