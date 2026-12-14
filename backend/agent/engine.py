from __future__ import annotations

import logging
import math
import os
from pathlib import Path
from typing import Dict, Optional

from dotenv import load_dotenv
from google import genai
from google.genai import types

from agent.schemas import (
    ChoiceOption,
    DestinationProfile,
    LLMResolvedDestination,
    LLMShockPayload,
    LLMVerdictPayload,
    MonthSnapshot,
    ShockEvent,
    SimulationState,
    StartSimulationRequest,
    StepSimulationRequest,
    TurnResponse,
    VerdictResponse,
)
from data.cities import (
    build_fallback_destination_profile,
    get_fallback_shock_event,
    lookup_curated_city,
    slugify_destination,
)

_ENV_PATH = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path=_ENV_PATH, override=True)
logger = logging.getLogger("japasim.engine")

_RESOLVED_CACHE: Dict[str, DestinationProfile] = {}
_WORKING_MODEL_CACHE: Optional[str] = None


def _get_model_name() -> str:
    load_dotenv(dotenv_path=_ENV_PATH, override=True)
    return os.getenv("GEMINI_MODEL", "gemini-4-neon").strip() or "gemini-4-neon"


def _candidate_models() -> list[str]:
    configured = _get_model_name()
    candidates: list[str] = []
    if _WORKING_MODEL_CACHE:
        candidates.append(_WORKING_MODEL_CACHE)
    for m in (configured, "gemini-2.5-flash", "gemini-2.0-flash"):
        if m and m not in candidates:
            candidates.append(m)
    return candidates


def _generate_structured(
    client: genai.Client,
    prompt: str,
    system_instruction: str,
    schema,
    temperature: float = 0.75,
):
    global _WORKING_MODEL_CACHE
    last_exc: Optional[Exception] = None
    for model_id in _candidate_models():
        try:
            response = client.models.generate_content(
                model=model_id,
                contents=prompt,
                config=types.GenerateContentConfig(
                    system_instruction=system_instruction,
                    response_mime_type="application/json",
                    response_schema=schema,
                    temperature=temperature,
                ),
            )
            _WORKING_MODEL_CACHE = model_id
            parsed = response.parsed
            if parsed is None and response.text:
                parsed = schema.model_validate_json(response.text)
            return parsed
        except Exception as exc:
            last_exc = exc
            err_str = str(exc).lower()
            if "404" in err_str or "not_found" in err_str or "not found" in err_str:
                logger.info("Model '%s' unavailable on endpoint, trying next fallback model.", model_id)
                continue
            raise
    if last_exc:
        raise last_exc
    return None


def _get_genai_client() -> Optional[genai.Client]:
    load_dotenv(dotenv_path=_ENV_PATH, override=True)
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    if not api_key or api_key == "your_gemini_api_key_here":
        return None
    try:
        return genai.Client(
            api_key=api_key,
            http_options=types.HttpOptions(timeout=20_000),
        )
    except Exception as exc:
        logger.warning("Failed to initialize google-genai Client: %s", exc)
        return None


def resolve_destination(query: str) -> DestinationProfile:
    """
    Resolves ANY city or country worldwide:
    1. Instant 0ms match against curated global Japa hubs.
    2. In-memory cache for previously resolved custom destinations.
    3. Dynamic Gemini structured profiling (LLMResolvedDestination).
    4. Multi-currency 55+ country deterministic fallback if offline/rate-limited.
    """
    cleaned = query.strip()
    curated = lookup_curated_city(cleaned)
    if curated:
        return curated

    cache_key = cleaned.lower()
    if cache_key in _RESOLVED_CACHE:
        return _RESOLVED_CACHE[cache_key]

    client = _get_genai_client()
    if client is not None:
        prompt = (
            f"Profile the realistic Year-1 relocation economics for a Nigerian moving from Lagos to '{cleaned}'. "
            f"If the user only entered a country name, pick its primary immigrant/economic hub city. "
            f"Use accurate local currency code, symbol, current realistic NGN exchange rate (Naira per 1 unit of local currency), "
            f"3 upfront Day-1 landing cost items (flight from Lagos, local rent deposit/bond norms, initial setup/permit/weather gear), "
            f"and 4-5 lean monthly immigrant living cost items (shared/modest rent, utilities/internet, groceries, transit, healthcare/statutory). "
            f"All amounts MUST be in the destination's local currency."
        )
        try:
            parsed: Optional[LLMResolvedDestination] = _generate_structured(
                client=client,
                prompt=prompt,
                system_instruction=(
                    "You are an expert global relocation economist for Nigerian emigrants. "
                    "Return strictly valid JSON matching the schema with realistic, non-zero figures."
                ),
                schema=LLMResolvedDestination,
                temperature=0.3,
            )

            if parsed and parsed.fx_rate_to_ngn > 0 and parsed.upfront_items and parsed.monthly_items:
                upfront_dict = {
                    item.label: round(max(1.0, float(item.amount)), 2)
                    for item in parsed.upfront_items[:4]
                }
                monthly_dict = {
                    item.label: round(max(1.0, float(item.amount)), 2)
                    for item in parsed.monthly_items[:6]
                }
                upfront_total = round(sum(upfront_dict.values()), 2)
                monthly_total = round(sum(monthly_dict.values()), 2)

                profile = DestinationProfile(
                    id=slugify_destination(f"{parsed.city_name}-{parsed.country}"),
                    city_name=parsed.city_name.strip(),
                    country=parsed.country.strip(),
                    airport_code=(parsed.airport_code.strip().upper()[:3] or "INT"),
                    flag_emoji=parsed.flag_emoji.strip() or "🌍",
                    currency_code=parsed.currency_code.strip().upper()[:4],
                    currency_symbol=parsed.currency_symbol,
                    fx_rate=round(float(parsed.fx_rate_to_ngn), 4),
                    upfront_cost_local=upfront_total,
                    upfront_breakdown=upfront_dict,
                    monthly_burn_local=monthly_total,
                    monthly_breakdown=monthly_dict,
                    pathway_income={
                        "student": round(max(0.0, float(parsed.student_monthly_income)), 2),
                        "job_hunter": round(max(0.0, float(parsed.job_hunter_survival_income)), 2),
                        "relocating_with_job": round(max(monthly_total * 1.15, float(parsed.skilled_worker_net_income)), 2),
                    },
                    visa_notes=parsed.visa_notes.strip(),
                    is_custom=True,
                )
                _RESOLVED_CACHE[cache_key] = profile
                return profile
        except Exception as exc:
            logger.warning("Gemini destination resolve fallback for '%s': %s", cleaned, exc)

    fallback = build_fallback_destination_profile(cleaned)
    _RESOLVED_CACHE[cache_key] = fallback
    return fallback


def _profile_from_state(state: SimulationState) -> DestinationProfile:
    return DestinationProfile(
        id=state.city_id,
        city_name=state.city_name,
        country=state.country,
        airport_code=state.airport_code,
        flag_emoji=state.flag_emoji,
        currency_code=state.currency_code,
        currency_symbol=state.currency_symbol,
        fx_rate=state.fx_rate,
        upfront_cost_local=state.upfront_cost_local,
        upfront_breakdown=state.upfront_breakdown,
        monthly_burn_local=state.monthly_burn_local,
        monthly_breakdown=state.monthly_breakdown,
        pathway_income={
            state.pathway: state.monthly_income_local,
        },
        visa_notes=state.visa_notes,
        is_custom=False,
    )


def generate_shock_event(state: SimulationState) -> ShockEvent:
    """
    Generates a brutally realistic, city- and country-specific monthly shock dilemma
    via Gemini (gemini-4-neon) with strict bounds validation and automatic fallback.
    """
    client = _get_genai_client()
    profile = _profile_from_state(state)

    if client is not None:
        tone_instruction = (
            "Write `title`, `narrative`, choice `label`, `description`, and `outcome_note` in sharp, authentic Nigerian Pidgin English "
            "(natural Lagos/diaspora vibe — clear, witty, not caricatured). Keep `agent_brain_context` in crisp fintech English."
            if state.language == "pidgin"
            else "Write in crisp, vivid, culturally relatable Plain English tailored to a Nigerian immigrant abroad."
        )

        pathway_label = {
            "student": "International Student (subject to strict student work-hour limits & tuition/attendance pressure)",
            "job_hunter": "Job Hunter / Work Permit holder searching for local full-time employment while doing survival gigs",
            "relocating_with_job": "Sponsored Skilled Worker navigating probation, heavy taxes, housing deposits, and diaspora family pressure",
        }[state.pathway]

        max_shock_cost = round(state.monthly_burn_local * 0.55, 2)
        typ_shock_cost = round(state.monthly_burn_local * 0.25, 2)

        prompt = (
            f"Generate Month {state.month} of 12 relocation shock event for a Nigerian living in {state.city_name}, {state.country}.\n"
            f"- Pathway: {pathway_label}\n"
            f"- Currency: {state.currency_code} ({state.currency_symbol}), FX: ₦{state.fx_rate:,.2f} per 1 {state.currency_code}\n"
            f"- Current Bank Balance: {state.currency_symbol}{state.balance_local:,.2f}\n"
            f"- Monthly Fixed Living Burn: {state.currency_symbol}{state.monthly_burn_local:,.2f}\n"
            f"- Current Monthly Net Income: {state.currency_symbol}{state.monthly_income_local:,.2f}\n"
            f"- Current Stress Meter: {state.stress}% (100% = burnout Game Over)\n"
            f"- Local Context: {state.visa_notes}\n"
            f"- Previously Seen Events (DO NOT repeat these topics): {state.seen_event_titles}\n\n"
            f"Rules for the 3 choices (IDs MUST be 'A', 'B', 'C'):\n"
            f"1. Make the dilemma hyper-specific to {state.city_name}, {state.country} (real local agencies, transit systems, tax codes, weather, housing laws, or diaspora 'Black Tax' dynamics).\n"
            f"2. `cost_delta` is in {state.currency_code}: negative for spending money (keep between -{max_shock_cost} and 0), positive ONLY if grinding extra shifts/gigs (up to +{typ_shock_cost}).\n"
            f"3. `recurring_income_delta` should usually be 0, EXCEPT on realistic work/career milestones where landing shifts or a job permanently adds income (up to +{round(state.monthly_burn_local * 0.65, 2)}).\n"
            f"4. `stress_delta` must create genuine money-vs-sanity trade-offs (between -20 and +28).\n"
            f"5. `agent_brain_context` should be a 1-line live telemetry string like: 'Factoring {state.city_name} Winter Tariff • Visa Rules • Month {state.month} Cash Runway'.\n"
            f"6. {tone_instruction}"
        )

        try:
            parsed: Optional[LLMShockPayload] = _generate_structured(
                client=client,
                prompt=prompt,
                system_instruction=(
                    "You are the JapaSim Survival Game Director. You craft brutally realistic, "
                    "financially grounded monthly dilemmas for Nigerians relocating abroad. "
                    "Never break JSON schema."
                ),
                schema=LLMShockPayload,
                temperature=0.85,
            )

            if parsed and len(parsed.choices) >= 3:
                ids = ["A", "B", "C"]
                clean_choices = []
                max_abs = state.monthly_burn_local * 0.85
                for idx, ch in enumerate(parsed.choices[:3]):
                    clamped_cost = max(-max_abs, min(max_abs * 0.6, float(ch.cost_delta)))
                    clamped_rec = max(-max_abs * 0.3, min(max_abs * 0.85, float(ch.recurring_income_delta)))
                    clamped_stress = max(-25, min(32, int(ch.stress_delta)))
                    clean_choices.append(
                        ChoiceOption(
                            id=ids[idx],  # type: ignore[arg-type]
                            label=ch.label.strip(),
                            description=ch.description.strip(),
                            cost_delta=round(clamped_cost, 2),
                            recurring_income_delta=round(clamped_rec, 2),
                            stress_delta=clamped_stress,
                            outcome_note=ch.outcome_note.strip(),
                        )
                    )

                return ShockEvent(
                    month=state.month,
                    title=parsed.title.strip(),
                    category=parsed.category,
                    severity=parsed.severity,
                    narrative=parsed.narrative.strip(),
                    agent_brain_context=parsed.agent_brain_context.strip(),
                    choices=clean_choices,
                )
        except Exception as exc:
            logger.warning("Gemini shock generation fallback on Month %s: %s", state.month, exc)

    return get_fallback_shock_event(
        profile=profile,
        month=state.month,
        pathway=state.pathway,
        language=state.language,
        seen_titles=state.seen_event_titles,
    )


def _split_fixed_burn(monthly_breakdown: Dict[str, float]) -> Dict[str, float]:
    """Splits monthly fixed burn into Housing vs Everyday Living for accurate drain attribution."""
    rent_part = 0.0
    other_part = 0.0
    for k, v in monthly_breakdown.items():
        kl = k.lower()
        if any(w in kl for w in ("rent", "warmmiete", "studio", "house", "flat", "condo", "apartment")):
            rent_part += v
        else:
            other_part += v
    if rent_part == 0.0:
        total = sum(monthly_breakdown.values())
        rent_part = round(total * 0.55, 2)
        other_part = round(total - rent_part, 2)
    return {
        "Rent & Housing": round(rent_part, 2),
        "Utilities, Food & Transit": round(other_part, 2),
    }


def start_simulation(req: StartSimulationRequest) -> TurnResponse:
    """
    Deterministically converts starting Naira savings to local currency, deducts Day-1
    upfront landing costs, initializes Month 1 state, and generates the Month 1 ShockEvent.
    """
    profile = req.resolved_profile or resolve_destination(req.destination)

    # Recompute upfront & monthly totals deterministically from itemized breakdowns when present
    upfront_breakdown = {
        k: round(max(0.0, float(v)), 2) for k, v in profile.upfront_breakdown.items()
    }
    monthly_breakdown = {
        k: round(max(0.0, float(v)), 2) for k, v in profile.monthly_breakdown.items()
    }
    upfront_local = (
        round(sum(upfront_breakdown.values()), 2)
        if upfront_breakdown
        else round(max(0.0, float(profile.upfront_cost_local)), 2)
    )
    monthly_burn_local = (
        round(sum(monthly_breakdown.values()), 2)
        if monthly_breakdown
        else round(max(0.0, float(profile.monthly_burn_local)), 2)
    )

    starting_local = round(req.starting_naira / profile.fx_rate, 2)
    landing_balance_local = round(starting_local - upfront_local, 2)
    landing_balance_naira = round(landing_balance_local * profile.fx_rate, 2)

    starting_stress_map = {
        "student": 28,
        "job_hunter": 38,
        "relocating_with_job": 32,
    }
    initial_stress = starting_stress_map[req.pathway]

    # Single source of truth: profile.pathway_income already encodes each pathway's baseline net monthly earnings
    initial_monthly_income = round(
        max(0.0, float(profile.pathway_income.get(req.pathway, 0.0))), 2
    )

    landing_snapshot = MonthSnapshot(
        month=0,
        label="Landing",
        balance_local=landing_balance_local,
        balance_naira=landing_balance_naira,
        stress=initial_stress,
        event_title=f"Landed in {profile.city_name} (Flight + Deposit Deducted)",
        choice_label="Day-1 Arrival",
        net_delta_local=round(-upfront_local, 2),
    )

    drain_tracker: Dict[str, float] = {
        "Upfront Flight & Deposit": upfront_local,
    }

    state = SimulationState(
        city_id=profile.id,
        city_name=profile.city_name,
        country=profile.country,
        airport_code=profile.airport_code,
        flag_emoji=profile.flag_emoji,
        currency_code=profile.currency_code,
        currency_symbol=profile.currency_symbol,
        fx_rate=profile.fx_rate,
        visa_notes=profile.visa_notes,
        pathway=req.pathway,
        language=req.language,
        month=1,
        starting_naira=round(req.starting_naira, 2),
        starting_local=starting_local,
        upfront_cost_local=upfront_local,
        upfront_breakdown=upfront_breakdown,
        balance_local=landing_balance_local,
        balance_naira=landing_balance_naira,
        monthly_burn_local=monthly_burn_local,
        monthly_breakdown=monthly_breakdown,
        monthly_income_local=initial_monthly_income,
        stress=initial_stress,
        status="active",
        drain_by_category=drain_tracker,
        seen_event_titles=[],
        history=[landing_snapshot],
        current_event=None,
    )

    if landing_balance_local <= 0:
        state.status = "game_over_broke"
        msg = (
            f"Wiped out on arrival in {profile.city_name}! Your ₦{req.starting_naira:,.0f} "
            f"({profile.currency_symbol}{starting_local:,.0f}) couldn't cover Day-1 flight & deposit "
            f"({profile.currency_symbol}{upfront_local:,.0f})."
        )
        return TurnResponse(state=state, last_step_summary=msg)

    first_event = generate_shock_event(state)
    state.current_event = first_event
    state.seen_event_titles.append(first_event.title)

    summary = (
        f"Landed in {profile.city_name}! Deducted {profile.currency_symbol}{upfront_local:,.0f} "
        f"for flight, housing deposit & setup."
    )
    return TurnResponse(state=state, last_step_summary=summary)


def step_simulation(req: StepSimulationRequest) -> TurnResponse:
    """
    Deterministically applies the user's chosen reaction, deducts monthly fixed burn,
    adds monthly net income, checks win/loss conditions, and generates next month's shock.
    """
    state = req.state.model_copy(deep=True)

    if state.status != "active" or state.current_event is None:
        return TurnResponse(state=state, last_step_summary="Simulation has already concluded.")

    event = state.current_event
    selected: Optional[ChoiceOption] = next(
        (c for c in event.choices if c.id == req.choice_id),
        None,
    )
    if selected is None:
        selected = event.choices[0]

    # 1. Apply any permanent recurring monthly income change from this choice
    if selected.recurring_income_delta != 0:
        state.monthly_income_local = round(
            max(0.0, state.monthly_income_local + selected.recurring_income_delta), 2
        )

    # 2. Exact deterministic monthly cashflow arithmetic
    fixed_net_local = round(state.monthly_income_local - state.monthly_burn_local, 2)
    total_month_delta = round(fixed_net_local + selected.cost_delta, 2)
    state.balance_local = round(state.balance_local + total_month_delta, 2)
    state.balance_naira = round(state.balance_local * state.fx_rate, 2)

    # 3. Attribute spending across granular categories for post-mortem accuracy
    fixed_parts = _split_fixed_burn(state.monthly_breakdown)
    for cat_name, cat_amt in fixed_parts.items():
        state.drain_by_category[cat_name] = round(
            state.drain_by_category.get(cat_name, 0.0) + cat_amt, 2
        )
    if selected.cost_delta < 0:
        shock_bucket = f"Shocks: {event.category}"
        state.drain_by_category[shock_bucket] = round(
            state.drain_by_category.get(shock_bucket, 0.0) + abs(selected.cost_delta), 2
        )

    # 4. Exact deterministic stress update clamped to [0, 100]
    state.stress = max(0, min(100, state.stress + selected.stress_delta))

    # 5. Append MonthSnapshot for Recharts trajectory & survival ledger
    snapshot = MonthSnapshot(
        month=state.month,
        label=f"M{state.month}",
        balance_local=state.balance_local,
        balance_naira=state.balance_naira,
        stress=state.stress,
        event_title=event.title,
        choice_label=f"{selected.id}: {selected.label}",
        net_delta_local=total_month_delta,
    )
    state.history.append(snapshot)

    # 6. Check Game Over or Month 12 Victory
    if state.balance_local <= 0:
        state.status = "game_over_broke"
        state.current_event = None
        return TurnResponse(state=state, last_step_summary=selected.outcome_note)

    if state.stress >= 100:
        state.status = "game_over_burnout"
        state.current_event = None
        return TurnResponse(state=state, last_step_summary=selected.outcome_note)

    if state.month >= 12:
        state.status = "survived"
        state.current_event = None
        return TurnResponse(state=state, last_step_summary=selected.outcome_note)

    # 7. Advance to next month & generate next country-specific shock event
    state.month += 1
    next_event = generate_shock_event(state)
    state.current_event = next_event
    if next_event.title not in state.seen_event_titles:
        state.seen_event_titles.append(next_event.title)

    return TurnResponse(state=state, last_step_summary=selected.outcome_note)


def generate_verdict(state: SimulationState) -> VerdictResponse:
    """
    Deterministically computes biggest money drain and exact extra Naira buffer needed
    for a safe 3-month emergency cushion, then generates the AI post-mortem verdict/roast.
    """
    months_completed = max(
        0,
        len([h for h in state.history if h.month >= 1]),
    )

    if state.drain_by_category:
        top_label, top_local = max(state.drain_by_category.items(), key=lambda kv: kv[1])
    else:
        top_label, top_local = "Upfront Flight & Deposit", state.upfront_cost_local

    top_local = round(top_local, 2)
    top_naira = round(top_local * state.fx_rate, 2)

    # Compute exact extra Naira buffer needed to finish Month 12 with a 3-month emergency cushion
    safe_reserve_local = state.monthly_burn_local * 3.0
    remaining_months = max(0, 12 - months_completed)
    monthly_deficit_local = max(0.0, state.monthly_burn_local - state.monthly_income_local)
    projected_remaining_gap = remaining_months * (monthly_deficit_local + state.monthly_burn_local * 0.15)

    shortfall_local = max(0.0, (safe_reserve_local + projected_remaining_gap) - state.balance_local)
    raw_extra_naira = shortfall_local * state.fx_rate
    recommended_extra_naira = (
        float(math.ceil(raw_extra_naira / 50_000.0) * 50_000)
        if raw_extra_naira > 0
        else 0.0
    )

    if state.status == "survived":
        headline = "SURVIVED YEAR 1"
        subheadline = f"Conquered 12 brutal months in {state.city_name}, {state.country}"
        verdict_status = "survived"
    elif state.status == "game_over_burnout":
        m_fail = max(1, months_completed)
        headline = f"BURNED OUT IN MONTH {m_fail}"
        subheadline = f"Stress hit 100% in {state.city_name} — the hustle broke your health"
        verdict_status = "game_over_burnout"
    else:
        m_fail = max(1, months_completed)
        headline = "WIPED OUT ON ARRIVAL" if months_completed == 0 else f"WIPED OUT IN MONTH {m_fail}"
        subheadline = f"Bank balance hit zero in {state.city_name}, {state.country}"
        verdict_status = "game_over_broke"

    verdict_text = ""
    survival_tips = []

    client = _get_genai_client()
    if client is not None:
        tone = (
            "authentic, sharp, funny yet empathetic Nigerian Pidgin English"
            if state.language == "pidgin"
            else "punchy, brutally honest, witty Plain English"
        )
        prompt = (
            f"Generate a post-mortem relocation verdict for a Nigerian who moved to {state.city_name}, {state.country}.\n"
            f"- Outcome: {headline} ({subheadline})\n"
            f"- Pathway: {state.pathway}\n"
            f"- Starting Savings: ₦{state.starting_naira:,.0f} ({state.currency_symbol}{state.starting_local:,.0f})\n"
            f"- Final Balance: {state.currency_symbol}{state.balance_local:,.2f} (₦{state.balance_naira:,.0f})\n"
            f"- Final Stress: {state.stress}%\n"
            f"- Biggest Money Drain: {top_label} ({state.currency_symbol}{top_local:,.0f})\n"
            f"- Recommended Extra Naira Buffer before flying: ₦{recommended_extra_naira:,.0f}\n"
            f"- Key History: {[f'{h.label}: {h.event_title} -> {h.choice_label}' for h in state.history[-5:]]}\n\n"
            f"Write `verdict_text` (2-3 vivid sentences) and `survival_tips` (3 actionable tips specific to {state.city_name}, {state.country}) in {tone}."
        )
        try:
            parsed: Optional[LLMVerdictPayload] = _generate_structured(
                client=client,
                prompt=prompt,
                system_instruction="You are JapaSim's brutally honest diaspora financial advisor. Return strict JSON.",
                schema=LLMVerdictPayload,
                temperature=0.8,
            )
            if parsed and parsed.verdict_text:
                verdict_text = parsed.verdict_text.strip()
                survival_tips = [t.strip() for t in parsed.survival_tips[:3] if t.strip()]
        except Exception as exc:
            logger.warning("Gemini verdict fallback triggered: %s", exc)

    if not verdict_text:
        is_pg = state.language == "pidgin"
        if verdict_status == "survived":
            verdict_text = (
                f"Omo, give yourself accolades! You survive 12 heavy months for {state.city_name} with "
                f"{state.currency_symbol}{state.balance_local:,.0f} still standing for account, even after {top_label} chop plenty money. "
                f"To breathe well without heart palpitations next time, hold extra ₦{recommended_extra_naira:,.0f} buffer before boarding plane."
                if is_pg
                else f"Against steep odds, you survived all 12 months in {state.city_name} with "
                f"{state.currency_symbol}{state.balance_local:,.0f} left in the bank despite {top_label} eating through your savings. "
                f"Adding an extra ₦{recommended_extra_naira:,.0f} pre-departure buffer would turn bare-knuckle survival into a comfortable landing."
            )
        elif verdict_status == "game_over_burnout":
            verdict_text = (
                f"Money still remain small ({state.currency_symbol}{state.balance_local:,.0f}), but {state.city_name} hustle nearly wound you! "
                f"Your stress hit 100% for Month {max(1, months_completed)} because you carry every shock for head instead of buying peace of mind. "
                f"Pack extra ₦{recommended_extra_naira:,.0f} before japa so you no go work yourself enter hospital."
                if is_pg
                else f"You didn't run out of cash first—you ran out of nervous system. Hitting 100% stress in Month {max(1, months_completed)} "
                f"shows how {state.city_name}'s relentless grind punishes thin financial margins. "
                f"An extra ₦{recommended_extra_naira:,.0f} cushion lets you buy back sleep and sanity during Year 1."
            )
        else:
            verdict_text = (
                f"Chai! {state.city_name} billing no get joy at all. Between Day-1 deposit and {top_label} "
                f"({state.currency_symbol}{top_local:,.0f}), your ₦{state.starting_naira:,.0f} melt finish by Month {max(1, months_completed)}. "
                f"No try this route without stacking extra ₦{recommended_extra_naira:,.0f} runway on top!"
                if is_pg
                else f"{state.city_name} showed zero mercy to an under-buffered Naira bankroll. Between upfront landing costs and "
                f"{top_label} ({state.currency_symbol}{top_local:,.0f}), your ₦{state.starting_naira:,.0f} evaporated by Month {max(1, months_completed)}. "
                f"Stack at least ₦{recommended_extra_naira:,.0f} more before booking that one-way flight."
            )

    if len(survival_tips) < 3:
        survival_tips = [
            f"Ring-fence {state.currency_symbol}{state.upfront_cost_local:,.0f} strictly for {state.city_name} flight, deposit & arrival setup—never count deposit money as living runway.",
            f"Keep at least 3 months of {state.city_name} fixed burn ({state.currency_symbol}{state.monthly_burn_local * 3:,.0f}) untouched before promising diaspora remittances home.",
            f"Set a strict monthly 'Black Tax' & emergency cap in {state.currency_code} so Naira FX swings don't derail your visa compliance.",
        ]

    return VerdictResponse(
        status=verdict_status,  # type: ignore[arg-type]
        headline=headline,
        subheadline=subheadline,
        months_completed=months_completed,
        final_balance_local=state.balance_local,
        final_balance_naira=state.balance_naira,
        final_stress=state.stress,
        biggest_money_drain_label=top_label,
        biggest_money_drain_local=top_local,
        biggest_money_drain_naira=top_naira,
        verdict_text=verdict_text,
        survival_tips=survival_tips,
        recommended_extra_naira_buffer=recommended_extra_naira,
    )
