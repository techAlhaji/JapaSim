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
from data.scenario_pidgin import SCENARIO_PIDGIN
from data.scenarios import SCENARIOS_BY_DESTINATION, SCENARIOS_BY_ID

# Configurable simulation pacing weights for likelihood classes.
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

# Scenarios whose choices optimize or inflate a living-cost category ALREADY
# represented in baseline `monthly_breakdown` (rent, transit, groceries, retail).
# Signed multipliers are applied to the incremental baseline magnitude:
#   negative = recurring monthly expense REDUCTION (saving vs. baseline)
#   0.0      = baseline unchanged (no double-counting!)
#   positive = genuine ADDITIONAL monthly expense above baseline
_BASELINE_OPTIMIZATION_DELTAS: Dict[str, Dict[str, float]] = {
    # Commute optimization vs. baseline transit
    "uk_man_06_bee_network_commute_pass": {"A": -0.35, "B": 0.0, "C": 0.0},
    "ca_tor_07_ttc_presto_commute_budget": {"A": -0.35, "B": 0.0, "C": 1.25},
    "de_ber_07_deutschlandticket_subscription": {"A": -0.30, "B": -0.45, "C": 0.80},
    "ae_dxb_06_rta_nol_metro_commute": {"A": -0.35, "B": 0.0, "C": 1.40},
    "ie_dub_06_tfi_leap_90min_and_student_card": {"A": -0.35, "B": -0.50, "C": 0.85},
    "au_syd_04_opal_weekly_fare_cap": {"A": -0.30, "B": -0.45, "C": 1.30},
    "rw_kgl_06_tap_and_go_and_moto_commute": {"A": -0.35, "B": 0.0, "C": 1.35},
    # Housing & grocery optimization vs. baseline rent/groceries
    "rw_kgl_05_kigali_expat_vs_local_rent_pricing": {"A": 0.0, "B": -0.45, "C": 1.50},
    "rw_kgl_08_imported_groceries_vs_kimironko_market": {"A": -0.40, "B": 0.0, "C": 1.35},
    "ae_dxb_17_student_dorm_vs_metro_commute": {"A": -0.35, "B": 0.0, "C": 1.20},
    "rw_kgl_16_kigali_campus_housing_vs_remera": {"A": -0.35, "B": 0.0, "C": 1.35},
    # VAT / Sales-tax / Summer grocery & delivery choices
    "ae_dxb_10_summer_heat_and_vat_grocery_budget": {"A": 0.0, "B": -0.30, "C": 1.50},
    "us_hou_08_houston_sales_tax_and_tipping": {"A": 0.0, "B": 0.45, "C": 1.45},
    "ca_tor_04_ontario_hst_checkout_shock": {"A": 0.0, "B": 0.50, "C": 1.10},
    # Utility optimization vs. unmonitored usage
    "uk_man_05_winter_energy_cap_spike": {"A": 1.0, "B": 0.60, "C": 0.0},
    "ie_dub_09_winter_damp_and_electricity_bills": {"A": 0.45, "B": 0.70, "C": 1.35},
    "us_hou_04_ercot_summer_ac_and_hurricane_prep": {"A": 0.55, "B": 0.35, "C": 1.35},
    "rw_kgl_07_prepaid_cashpower_and_fibre_setup": {"A": -0.25, "B": 0.45, "C": 1.15},
    "au_syd_10_sydney_cost_of_groceries_and_power": {"A": -0.30, "B": 0.35, "C": 1.25},
}

# Explicit multipliers for scenarios where choice ordering is NOT A=highest..C=lowest
# (e.g., where Choice C is delaying compliance / suffering a worse penalty).
_EXPLICIT_SCENARIO_CHOICE_SCALES: Dict[str, Dict[str, float]] = {
    "ie_dub_02_revenue_emergency_tax": {"A": 0.0, "B": 0.60, "C": 1.25},
    "au_syd_01_tfn_top_rate_withholding": {"A": 0.0, "B": 0.60, "C": 1.25},
    "uk_man_03_hmrc_emergency_tax": {"A": 0.0, "B": 0.65, "C": 0.45},
    "de_ber_02_steuerklasse_vi_payroll": {"A": 0.0, "B": 0.65, "C": 0.0},
    "us_hou_05_fica_withholding_check_for_f1": {"A": 1.0, "B": 0.85, "C": 1.0},
    "ie_dub_04_paye_prsi_usc_gross_to_net": {"A": 0.0, "B": 0.35, "C": 0.65},
    "rw_kgl_03_rra_paye_and_rssb_deductions": {"A": 0.0, "B": 0.0, "C": 0.65},
    "de_ber_03_rundfunkbeitrag_letter": {"A": 0.50, "B": 1.0, "C": 1.50},
    "ae_dxb_04_iloe_mandatory_subscription": {"A": 1.0, "B": 1.0, "C": 4.0},
}

# Per-choice financial interpretation overrides (take precedence over every other rule).
# Each entry: choice_id -> {"cost": x, "rec": y, "abs": 1.0 (optional)}
#   cost = one-time cash flow (negative = expense, positive = income)
#   rec  = recurring monthly EXPENSE change (negative = saving vs. baseline burn)
#   abs  = present -> values are absolute statutory amounts in destination currency
#          absent  -> values are factors of the scenario's baseline magnitude
# Interpretation notes (why each exists):
#  uk_man_02  Council Tax/Bills is already in Manchester baseline burn -> no extra charge; stress only.
#  de_ber_03  Rundfunkbeitrag already in Berlin baseline; sharing the household fee saves half (EUR 18.36 verified).
#  de_ber_05  GKV already in Berlin baseline ('Statutory Health / Buffer'); backdated premiums are unquantified.
#  us_hou_02  Houston baseline already holds 'Car Note / Uber & Metro Transit'; only a car + insurance is extra.
#  ae_dxb_04  ILOE is NOT in Dubai baseline. Assumes the AED 5/month salary tier (<= AED 16,000 basic); the
#             statutory non-subscription fine is AED 400 (see Stage 7A basis note). Tier is an assumption.
#  ie_dub_04 / rw_kgl_03  Gross-to-net deductions are already reflected in net take-home pay; planning from the
#             gross figure is a budgeting mistake (stress), not an extra recurring charge.
#  ie_dub_02 / au_syd_01  Statutory withholding is an ESTIMATE on net income (gross is not modelled); delaying
#             compliance costs at most one full estimated month, never more than 100%.
_CHOICE_OVERRIDES: Dict[str, Dict[str, Dict[str, float]]] = {
    "uk_man_02_council_tax_student_exemption": {
        "A": {"cost": 0.0, "rec": 0.0},
        "B": {"cost": 0.0, "rec": 0.0},
        "C": {"cost": 0.0, "rec": 0.0},
    },
    "de_ber_03_rundfunkbeitrag_letter": {
        "A": {"cost": 0.0, "rec": -9.18, "abs": 1.0},
        "B": {"cost": 0.0, "rec": 0.0},
        "C": {"cost": 0.0, "rec": 0.0},
    },
    "de_ber_05_gkv_health_insurance_setup": {
        "A": {"cost": 0.0, "rec": 0.0},
        "B": {"cost": 0.0, "rec": 0.0},
        "C": {"cost": 0.0, "rec": 0.0},
    },
    "us_hou_02_texas_car_and_auto_insurance": {
        "A": {"cost": 0.0, "rec": 0.0},
        "B": {"cost": 0.0, "rec": 1.0},
        "C": {"cost": 0.0, "rec": 0.55},
    },
    "ae_dxb_04_iloe_mandatory_subscription": {
        "A": {"cost": -60.0, "rec": 0.0, "abs": 1.0},
        "B": {"cost": 0.0, "rec": 5.0, "abs": 1.0},
        "C": {"cost": -400.0, "rec": 0.0, "abs": 1.0},
    },
    "ie_dub_04_paye_prsi_usc_gross_to_net": {
        "A": {"cost": 0.0, "rec": 0.0},
        "B": {"cost": 0.0, "rec": 0.0},
        "C": {"cost": 0.0, "rec": 0.0},
    },
    "rw_kgl_03_rra_paye_and_rssb_deductions": {
        "A": {"cost": 0.0, "rec": 0.0},
        "B": {"cost": 0.0, "rec": 0.0},
        "C": {"cost": 0.0, "rec": 0.0},
    },
    "ie_dub_02_revenue_emergency_tax": {
        "A": {"cost": 0.0, "rec": 0.0},
        "B": {"cost": -0.60, "rec": 0.0},
        "C": {"cost": -1.00, "rec": 0.0},
    },
    "au_syd_01_tfn_top_rate_withholding": {
        "A": {"cost": 0.0, "rec": 0.0},
        "B": {"cost": -0.60, "rec": 0.0},
        "C": {"cost": -1.00, "rec": 0.0},
    },
}

_PENALTY_CHOICE_KEYWORDS = (
    "ignore",
    "delay",
    "late",
    "miss",
    "overstay",
    "unverified",
    "scam",
    "scams",
    "luxury",
    "delivery",
    "variable rate",
    "unmonitored",
    "out-of-network",
    "above asking",
    "credit balance",
    "cash-in-hand",
    "below-award",
    "gross offer",
)

_FRUGAL_CHOICE_KEYWORDS = (
    "split",
    "share",
    "capped",
    "budgeted",
    "second-hand",
    "outlet",
    "subsidized",
    "teaching hospital",
    "university",
    "student health",
    "public",
    "vhs",
    "negotiate",
    "fixed-rate",
    "direct-billing",
)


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
        if destination_id == "sydney":
            flags.append("casual_employment")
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

    if state.month >= 2:
        flags.add("has_private_tenancy")
        if state.city_id == "berlin":
            flags.add("anmeldung_completed")
        if state.city_id == "dubai":
            flags.add("has_ejari")
        if state.city_id == "kigali":
            flags.add("residence_permit_approved")
        if state.monthly_income_local > 0:
            flags.add("first_local_payslip")
            flags.add("pending_tax_registration")
            flags.add("has_work_authorization")

    resolved_set = set(state.resolved_event_ids)
    if resolved_set & {
        "uk_man_03_hmrc_emergency_tax",
        "de_ber_02_steuerklasse_vi_payroll",
        "ie_dub_02_revenue_emergency_tax",
        "au_syd_01_tfn_top_rate_withholding",
    }:
        flags.add("prior_emergency_tax")

    if state.month >= 3 and state.monthly_income_local > 0:
        flags.add("paye_tax_paid")
        flags.add("active_payroll")

    if state.month >= 4:
        flags.add("active_job_search")
        if state.pathway in ("job_hunter", "relocating_with_job"):
            flags.add("consulting_eligible")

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


def _compute_paced_month_target(
    state: SimulationState,
    *,
    limit: int,
    remaining_eligible_count: int,
    has_pending_follow_ups: bool,
    total_unresolved_pathway_count: Optional[int] = None,
) -> int:
    """
    Pace monthly event counts across the 12-month lifecycle so each country's
    10–14 pathway-eligible scenarios cover nearly every month (leaving at most
    1–2 quiet months depending on the country, rather than exhausting the pool early).
    - Respects `limit` (max_events_per_month) strictly.
    - Never manufactures events when remaining_eligible_count == 0.
    - Schedules 2 events in Month 1 (or later months) only when total unresolved
      pathway supply comfortably exceeds remaining months.
    """
    if limit <= 0 or remaining_eligible_count <= 0:
        return 0
    if limit == 1:
        return 1

    remaining_months = max(1, 13 - state.month)
    pool_supply = (
        total_unresolved_pathway_count
        if total_unresolved_pathway_count is not None
        else remaining_eligible_count
    )

    if state.month == 1:
        if pool_supply >= 13:
            return min(limit, remaining_eligible_count)
        return 1

    if pool_supply >= remaining_months + 2 and (
        has_pending_follow_ups or remaining_eligible_count >= remaining_months + 2
    ):
        return min(limit, remaining_eligible_count)
    return 1


def select_scenarios_for_month(
    state: SimulationState,
    *,
    candidates: Optional[Sequence[ScenarioCandidate]] = None,
    max_events: Optional[int] = None,
) -> List[ScenarioCandidate]:
    """
    Deterministically select 0..max_events country-specific scenarios for the current month.
    - Honors queued follow-up scenarios first (when eligible).
    - Paces pool consumption across Months 1–12 to avoid front-loaded exhaustion.
    - Enforces category diversity and caps simultaneous high/critical severity events.
    - Uses a local reproducible PRNG seeded from simulation_seed + month + history length.
    - Returns [] cleanly when no scenarios are eligible (never manufactures fake events).
    """
    limit = state.max_events_per_month if max_events is None else max_events
    if limit <= 0:
        return []

    custom_pool_supplied = candidates is not None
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

    # Count currently eligible candidates & pending follow-ups to determine paced target
    initial_eligible = [c for c in pool if _can_add(c)]
    if not initial_eligible:
        return []

    pool_by_id = {c.id: c for c in pool}
    eligible_follow_ups = [
        pool_by_id[fid]
        for fid in state.pending_follow_up_ids
        if fid in pool_by_id and _can_add(pool_by_id[fid])
    ]

    if custom_pool_supplied:
        target_count = min(limit, len(initial_eligible))
    else:
        total_unresolved_pw = sum(
            1
            for c in pool
            if c.destination_id == state.city_id
            and state.pathway in c.affected_pathways
            and (
                not c.trigger_conditions.pathway_overrides
                or state.pathway in c.trigger_conditions.pathway_overrides
            )
            and c.trigger_conditions.max_month >= state.month
            and state.event_occurrences.get(c.id, 0) < c.max_occurrences
            and not (c.max_occurrences == 1 and c.id in resolved_set)
        )
        target_count = _compute_paced_month_target(
            state,
            limit=limit,
            remaining_eligible_count=len(initial_eligible),
            has_pending_follow_ups=bool(eligible_follow_ups),
            total_unresolved_pathway_count=total_unresolved_pw,
        )

    # 1. Prioritize eligible queued follow-ups first
    for cand in eligible_follow_ups:
        if len(selected) >= target_count:
            break
        if _can_add(cand):
            _commit(cand)

    # 2. Deterministically fill remaining slots using urgency + pacing weights + category diversity
    while len(selected) < target_count:
        eligible = [c for c in pool if _can_add(c)]
        if not eligible:
            break

        diverse = [c for c in eligible if c.category not in used_categories]
        pick_pool = diverse if diverse else eligible

        # Prefer expiring / narrow-window / seasonal scenarios before evergreen (max_month=12) ones
        expiring_now = [c for c in pick_pool if c.trigger_conditions.max_month <= state.month]
        if expiring_now:
            pick_pool = expiring_now
        else:
            narrow_or_seasonal = [
                c
                for c in pick_pool
                if c.trigger_conditions.max_month <= state.month + 2
                or bool(c.trigger_conditions.calendar_months)
            ]
            if narrow_or_seasonal:
                pick_pool = narrow_or_seasonal

        weights: List[float] = []
        for c in pick_pool:
            w = LIKELIHOOD_WEIGHTS.get(c.likelihood_class, 1.0)
            # Strongly prioritize pathway-exclusive scenarios so student, job_hunter,
            # and relocating_with_job journeys feel genuinely distinct and personal.
            if len(c.affected_pathways) == 1:
                w *= 4.5
            elif len(c.affected_pathways) == 2:
                w *= 1.8
            # In Months 4–11, give eligible positive opportunities stronger pacing weight
            # so they are realistically reachable without ever bypassing eligibility rules.
            if c.category == "positive_opportunity" and state.month >= 4:
                w *= 2.2
            weights.append(w)

        chosen = rng.choices(pick_pool, weights=weights, k=1)[0]
        _commit(chosen)

    # 3. Stable presentation order within the month
    selected.sort(key=lambda s: (_CATEGORY_ORDER.get(s.category, 99), s.id))
    return selected


def estimate_taxable_spending_base(state: SimulationState) -> float:
    """
    Derive an estimated taxable monthly spending base from itemized `monthly_breakdown`
    by excluding residential rent, statutory taxes/healthcare, and applying a 55%
    taxable-share estimate to groceries/utilities/transit (since basic unprepared food
    is often zero-rated). Falls back to 25% of monthly_burn_local only when no
    itemized breakdown exists.
    """
    if state.monthly_breakdown:
        non_rent_total = 0.0
        for label, amount in state.monthly_breakdown.items():
            low = label.lower()
            if any(ex in low for ex in ("rent", "housing", "council tax", "health", "insurance", "statutory", "tax")):
                continue
            non_rent_total += max(0.0, float(amount))
        if non_rent_total > 0:
            return round_currency_amount(non_rent_total * 0.55, state.currency_code)
    return round_currency_amount(state.monthly_burn_local * 0.25, state.currency_code)


def compute_percentage_amount(
    percentage_delta: float,
    percentage_base: str,
    state: SimulationState,
    *,
    explicit_transfer_amount: Optional[float] = None,
) -> float:
    """
    Calculate a deterministic monetary estimate from an explicit Stage 7A percentage_base.
    - `gross_monthly_income`: since JapaSim stores net take-home pay in `monthly_income_local`
      (and never fabricates gross salary), computes an explicitly estimated net-impact amount.
    - `taxable_spending`: derived from non-rent, non-statutory `monthly_breakdown` items.
    - `fx_transfer_amount`: uses `explicit_transfer_amount` when provided; otherwise uses an
      explicitly bounded 20%-of-burn transfer estimate.
    """
    rate = percentage_delta / 100.0
    if percentage_base in ("gross_monthly_income", "net_monthly_income"):
        base_val = state.monthly_income_local
    elif percentage_base == "monthly_burn":
        base_val = state.monthly_burn_local
    elif percentage_base == "taxable_spending":
        base_val = estimate_taxable_spending_base(state)
    elif percentage_base == "upfront_costs":
        base_val = state.upfront_cost_local
    elif percentage_base == "fx_transfer_amount":
        base_val = (
            max(0.0, float(explicit_transfer_amount))
            if explicit_transfer_amount is not None
            else state.monthly_burn_local * 0.20
        )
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
        if fe.percentage_delta is None:
            # Percentage is research-pending: never invent a percentage. Use the same
            # severity-scaled burn ratio calibration as other research_pending one-time items.
            severity_ratios = {"low": 0.10, "moderate": 0.20, "high": 0.30, "critical": 0.42}
            return round_currency_amount(
                state.monthly_burn_local * severity_ratios.get(scenario.severity, 0.20), curr
            )
        return compute_percentage_amount(
            fe.percentage_delta, fe.percentage_base or "monthly_burn", state
        )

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
        ratio = 0.10 if scenario.severity in ("low", "moderate") else 0.16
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


def _semantic_expense_multiplier(choice: ScenarioChoice) -> float:
    """
    Determine an economically sensible cost multiplier from choice text semantics
    rather than blind A/B/C position ordering:
    - Late fees, scams, unmonitored usage, or luxury upgrades cost MORE (1.25x).
    - Negotiated, shared, subsidized, or capped options cost LESS (0.55x).
    - Standard full-settlement options cost 1.0x.
    """
    text = f"{choice.label} {choice.summary}".lower()
    if any(kw in text for kw in _PENALTY_CHOICE_KEYWORDS):
        return 1.25
    if any(kw in text for kw in _FRUGAL_CHOICE_KEYWORDS):
        return 0.55
    return 1.0


def materialize_scenario_event(
    scenario: ScenarioCandidate,
    state: SimulationState,
) -> ShockEvent:
    """
    Deterministically convert a Stage 7A ScenarioCandidate into a playable ShockEvent
    with semantically accurate, currency-rounded ChoiceOptions:
    - Never uses blind A=1.0/B=0.6/C=0.35 scaling.
    - Baseline living-cost optimization choices produce recurring expense reductions
      or 0 incremental cost rather than double-counting baseline monthly burn.
    """
    curr = state.currency_code
    base_mag = _baseline_magnitude_local(scenario, state)
    is_deposit = _is_deposit_scenario(scenario)
    rec_months = scenario.recurring_effect.months_affected

    opt_deltas = _BASELINE_OPTIMIZATION_DELTAS.get(scenario.id)
    explicit_scales = _EXPLICIT_SCENARIO_CHOICE_SCALES.get(scenario.id)
    overrides = _CHOICE_OVERRIDES.get(scenario.id)
    is_estimate = (
        scenario.financial_effect.effect_type == "percentage_change"
        and scenario.financial_effect.percentage_base
        in ("gross_monthly_income", "net_monthly_income", "taxable_spending", "fx_transfer_amount")
    ) or scenario.financial_effect.cost_status == "research_pending"

    choices: List[ChoiceOption] = []

    for ch in scenario.available_choices:
        eff = ch.financial_effect_type
        cost_delta = 0.0
        rec_income_delta = 0.0
        rec_expense_delta = 0.0
        choice_rec_months: Optional[int] = None
        choice_is_deposit = False

        if overrides is not None and ch.id in overrides:
            ov = overrides[ch.id]
            absolute = "abs" in ov
            mult = 1.0 if absolute else base_mag
            cost_delta = round_currency_amount(ov.get("cost", 0.0) * mult, curr)
            rec_expense_delta = round_currency_amount(ov.get("rec", 0.0) * mult, curr)
            choice_rec_months = rec_months if rec_expense_delta != 0 else None
        elif eff == "non_financial":
            cost_delta = 0.0
        elif opt_deltas is not None and eff == "recurring_expense":
            # Incremental delta relative to baseline monthly burn:
            # negative = recurring monthly saving, 0 = baseline unchanged, positive = extra cost
            factor = opt_deltas.get(ch.id, 0.0)
            rec_expense_delta = round_currency_amount(base_mag * factor, curr)
            choice_rec_months = rec_months
        elif eff == "one_time_expense":
            scale = (
                explicit_scales[ch.id]
                if explicit_scales is not None and ch.id in explicit_scales
                else _semantic_expense_multiplier(ch)
            )
            cost_delta = -round_currency_amount(base_mag * scale, curr)
            choice_is_deposit = is_deposit and (
                "escrow" in ch.label.lower()
                or "deposit" in ch.label.lower()
                or "bond" in ch.label.lower()
                or "rbo" in ch.label.lower()
                or "online" in ch.label.lower()
            ) and "non-refundable" not in ch.label.lower() and "scam" not in ch.summary.lower()
        elif eff == "one_time_income":
            scale = (
                explicit_scales[ch.id]
                if explicit_scales is not None and ch.id in explicit_scales
                else 1.0
            )
            cost_delta = round_currency_amount(base_mag * scale, curr)
        elif eff == "recurring_expense":
            scale = (
                explicit_scales[ch.id]
                if explicit_scales is not None and ch.id in explicit_scales
                else _semantic_expense_multiplier(ch)
            )
            # When a one-time scenario offers a monthly-payment/instalment choice,
            # scale to an incremental monthly fraction rather than full lump sum.
            base_for_rec = (
                base_mag * 0.40
                if scenario.financial_effect.effect_type == "one_time_expense"
                else base_mag
            )
            rec_expense_delta = round_currency_amount(base_for_rec * scale, curr)
            choice_rec_months = rec_months
        elif eff == "recurring_income":
            scale = (
                explicit_scales[ch.id]
                if explicit_scales is not None and ch.id in explicit_scales
                else (1.0 if ch.id == "A" else 0.80)
            )
            rec_income_delta = round_currency_amount(max(0.0, base_mag * scale), curr)
            choice_rec_months = rec_months
        elif eff == "percentage_change":
            scale = (
                explicit_scales[ch.id]
                if explicit_scales is not None and ch.id in explicit_scales
                else _semantic_expense_multiplier(ch)
            )
            sign = 1.0 if scenario.category == "positive_opportunity" else -1.0
            cost_delta = round_currency_amount(sign * base_mag * scale, curr)

        stress_delta = _choice_stress_delta(ch, scenario)

        pg_entry = SCENARIO_PIDGIN.get(scenario.id) if state.language == "pidgin" else None
        pg_choice = pg_entry["choices"].get(ch.id) if pg_entry else None
        display_label = pg_choice["label"] if pg_choice else ch.label
        display_summary = pg_choice["summary"] if pg_choice else ch.summary
        est_suffix = " (rough estimate)" if state.language == "pidgin" else " (estimated impact)"

        choices.append(
            ChoiceOption(
                id=ch.id,
                label=display_label,
                description=(
                    f"{display_summary}{est_suffix}"
                    if is_estimate and (cost_delta != 0 or rec_expense_delta != 0 or rec_income_delta != 0)
                    else display_summary
                ),
                cost_delta=cost_delta,
                recurring_income_delta=rec_income_delta,
                recurring_expense_delta=rec_expense_delta,
                recurring_months=choice_rec_months,
                is_refundable_deposit=choice_is_deposit,
                stress_delta=stress_delta,
                outcome_note=f"{display_label}: {display_summary}",
                follow_up_ids=list(ch.follow_up_ids),
                triggers_flag=ch.triggers_flag,
            )
        )

    authorities = ", ".join(sorted({r.authority for r in scenario.source_references}))
    pg_event = SCENARIO_PIDGIN.get(scenario.id) if state.language == "pidgin" else None
    cat_pg_map = {
        "administrative": "Paperwork & Visa",
        "financial": "Money & House",
        "employment_education": "Work & School",
        "social_personal": "Life & People",
        "positive_opportunity": "Better Opportunity",
    }
    if state.language == "pidgin":
        brain_ctx = (
            f"Real Country Matter • {state.city_name}, {state.country} • "
            f"{cat_pg_map.get(scenario.category, scenario.category)} • Ref: {authorities}"
        )
    else:
        brain_ctx = (
            f"Country Realism • {state.city_name}, {state.country} • "
            f"{scenario.category.replace('_', ' ').title()} ({scenario.likelihood_class}) • Ref: {authorities}"
        )

    return ShockEvent(
        event_id=scenario.id,
        month=state.month,
        title=pg_event["title"] if pg_event else scenario.title,
        category=_DISPLAY_CATEGORY_MAP.get(scenario.category, "Social & Survival"),
        severity=_SEVERITY_TO_SHOCK.get(scenario.severity, "moderate"),
        narrative=pg_event["description"] if pg_event else scenario.description,
        agent_brain_context=brain_ctx,
        choices=choices,
        source_authorities=[r.authority for r in scenario.source_references],
    )


def apply_active_recurring_effects(
    state: SimulationState,
    *,
    target_month: Optional[int] = None,
) -> Tuple[float, float, List[ActiveRecurringEffect]]:
    """
    Compute net recurring income and net recurring expense change (expenses minus
    expense reductions) from effects active in `target_month` (defaults to `state.month`).
    Returns (extra_income_local, net_extra_expense_local, still_active_effects).
    Note: net_extra_expense_local may be negative when expense reductions exceed additions.
    """
    eval_month = state.month if target_month is None else target_month
    extra_income = 0.0
    net_extra_expense = 0.0
    updated: List[ActiveRecurringEffect] = []

    for eff in state.active_recurring_effects:
        if not eff.active:
            continue
        if eff.end_month is not None and eval_month > eff.end_month:
            continue
        if eff.start_month <= eval_month:
            if eff.effect_type == "recurring_income":
                extra_income += eff.amount_local
            elif eff.effect_type == "recurring_expense":
                net_extra_expense += eff.amount_local
            elif eff.effect_type == "recurring_expense_reduction":
                net_extra_expense -= eff.amount_local
        updated.append(eff)

    return (
        round_currency_amount(extra_income, state.currency_code),
        round_currency_amount(net_extra_expense, state.currency_code),
        updated,
    )


def register_choice_consequences(
    state: SimulationState,
    event: ShockEvent,
    selected: ChoiceOption,
) -> None:
    """
    Register non-retroactive recurring effects (expenses, income, or expense reductions),
    state flags, refundable deposits, occurrence counters, and validated follow-up event IDs.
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

    if selected.recurring_expense_delta != 0:
        is_saving = selected.recurring_expense_delta < 0
        prefix = "rec_sav" if is_saving else "rec_exp"
        eff_type = "recurring_expense_reduction" if is_saving else "recurring_expense"
        eff_id = f"{prefix}:{event.event_id or event.title}:{state.month}:{selected.id}"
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
                    effect_type=eff_type,
                    amount_local=round_currency_amount(abs(selected.recurring_expense_delta), state.currency_code),
                    start_month=state.month + 1,
                    end_month=end_m,
                )
            )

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
