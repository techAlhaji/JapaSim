from __future__ import annotations

from typing import List, Literal, Optional, Sequence, Tuple

from data.realism_schemas import (
    CostVerificationStatus,
    DurationType,
    FinancialEffect,
    FinancialEffectType,
    LikelihoodClass,
    PathwayTag,
    RecurringEffect,
    ScenarioCandidate,
    ScenarioCategory,
    ScenarioChoice,
    ScenarioSeverity,
    SourceReference,
    StressEffect,
)

VERIFIED_DATE = "2026-12-14"


def src(
    authority: str,
    title: str,
    url: str,
    tier: Literal["official", "secondary"] = "official",
) -> SourceReference:
    return SourceReference(
        authority=authority,
        title=title,
        url=url,
        source_tier=tier,
        verified_at=VERIFIED_DATE,
    )


def make_scenario(
    *,
    id: str,
    country_code: str,
    destination_id: str,
    title: str,
    description: str,
    category: ScenarioCategory,
    pathways: List[PathwayTag],
    likelihood: LikelihoodClass,
    severity: ScenarioSeverity,
    triggers: List[str],
    effect_type: FinancialEffectType,
    currency: Optional[str],
    cost_status: CostVerificationStatus,
    basis_note: str,
    amount_min: Optional[float] = None,
    amount_max: Optional[float] = None,
    percentage_delta: Optional[float] = None,
    stress_dir: Literal["increase", "decrease", "mixed", "neutral"] = "increase",
    stress_intensity: Literal["low", "moderate", "high"] = "moderate",
    stress_note: str = "Adjusts newcomer mental load based on response choice.",
    recurring_future: bool = False,
    recurring_months: Optional[int] = None,
    recurring_desc: Optional[str] = None,
    duration: DurationType = "one_time",
    choices: Sequence[Tuple[Literal["A", "B", "C"], str, str, FinancialEffectType, Literal["increase", "decrease", "neutral"]]],
    follow_ups: Optional[List[str]] = None,
    regional_qualification: str,
    sources: List[SourceReference],
) -> ScenarioCandidate:
    return ScenarioCandidate(
        id=id,
        country_code=country_code,
        destination_id=destination_id,
        title=title,
        description=description,
        category=category,
        affected_pathways=pathways,
        likelihood_class=likelihood,
        severity=severity,
        trigger_conditions=triggers,
        financial_effect=FinancialEffect(
            effect_type=effect_type,
            currency_code=currency,
            cost_status=cost_status,
            amount_min=amount_min,
            amount_max=amount_max,
            percentage_delta=percentage_delta,
            basis_note=basis_note,
        ),
        stress_effect=StressEffect(
            direction=stress_dir,
            intensity=stress_intensity,
            note=stress_note,
        ),
        recurring_effect=RecurringEffect(
            applies_to_future_months=recurring_future,
            months_affected=recurring_months,
            description=recurring_desc,
        ),
        duration=duration,
        available_choices=[
            ScenarioChoice(
                id=cid,
                label=clabel,
                summary=csum,
                financial_effect_type=ceff,
                stress_direction=cstress,
            )
            for cid, clabel, csum, ceff, cstress in choices
        ],
        follow_up_conditions=follow_ups or [],
        regional_qualification=regional_qualification,
        source_references=sources,
        last_verified_at=VERIFIED_DATE,
    )
