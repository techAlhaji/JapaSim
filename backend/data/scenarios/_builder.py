from __future__ import annotations

from typing import Dict, List, Literal, Optional, Sequence, Tuple, Union

from data.realism_schemas import (
    CostVerificationStatus,
    DurationType,
    FinancialEffect,
    FinancialEffectType,
    LikelihoodClass,
    PathwayTag,
    PercentageBase,
    RecurringEffect,
    ScenarioCandidate,
    ScenarioCategory,
    ScenarioChoice,
    ScenarioSeverity,
    SourceReference,
    StressEffect,
    TriggerSpec,
)

VERIFIED_DATE = "2026-12-14"

# Explicit deterministic migration table from Stage 7A legacy trigger tokens
# into typed TriggerSpec parameters (month bounds, calendar months, and normalized flags).
_MONTH_RANGE_TRIGGERS: Dict[str, Tuple[int, int]] = {
    "month_1_arrival": (1, 1),
    "month_1_to_2": (1, 2),
    "month_1_to_3": (1, 3),
    "month_1_to_4": (1, 4),
    "month_1_to_5": (1, 5),
    "month_1_to_6": (1, 6),
    "month_2_to_4": (2, 4),
    "month_2_to_5": (2, 5),
    "month_2_to_6": (2, 6),
    "month_2_to_7": (2, 7),
    "month_2_to_8": (2, 8),
    "month_2_to_9": (2, 9),
    "month_2_to_10": (2, 10),
    "month_3_to_6": (3, 6),
    "month_3_to_8": (3, 8),
    "month_3_to_9": (3, 9),
    "month_3_to_10": (3, 10),
    "month_4_to_10": (4, 10),
    "month_4_to_11": (4, 11),
    "month_5_to_8": (5, 8),
    "month_5_to_9": (5, 9),
    "month_5_to_10": (5, 10),
    "month_5_to_11": (5, 11),
    "month_6_to_11": (6, 11),
    "month_6_to_12": (6, 12),
    "month_7_to_12": (7, 12),
    "month_6_probation_passed": (6, 12),
    "month_8_to_12": (8, 12),
    "any_month": (1, 12),
    "everyday_spending": (1, 12),
    "monthly_groceries": (1, 12),
    "last_saturday_of_month": (1, 12),
}

_CALENDAR_MONTH_TRIGGERS: Dict[str, List[int]] = {
    "winter_months": [11, 12, 1, 2],
    "november_to_february": [11, 12, 1, 2],
    "january_to_march": [1, 2, 3],
    "march_to_april_tax_season": [3, 4],
    "may_to_september": [5, 6, 7, 8, 9],
    "june_to_september": [6, 7, 8, 9],
    "july_to_october": [7, 8, 9, 10],
}

# Controlled normalized flag vocabulary for Stage 7B state evaluation
_LEGACY_FLAG_MAP: Dict[str, str] = {
    "private_tenancy_search": "private_tenancy_search",
    "private_flat_lease": "has_private_tenancy",
    "private_tenancy_signed": "has_private_tenancy",
    "non_bills_included_flat": "tenant_pays_utilities",
    "daily_commute": "commutes_daily",
    "gta_commute": "commutes_daily",
    "commute_outside_metrorail": "commutes_outside_transit_core",
    "first_uk_payslip": "first_local_payslip",
    "first_german_payslip": "first_local_payslip",
    "first_irish_payslip": "first_local_payslip",
    "first_australian_payslip": "first_local_payslip",
    "first_us_student_payslip": "first_local_payslip",
    "first_rwanda_payslip": "first_local_payslip",
    "first_australian_job": "first_local_payslip",
    "missing_tax_code": "pending_tax_registration",
    "pending_steuer_id": "pending_tax_registration",
    "pending_ppsn_or_revenue_reg": "pending_tax_registration",
    "unplanned_dental_need": "unplanned_medical_or_dental",
    "unplanned_dental_or_rx": "unplanned_medical_or_dental",
    "medical_event": "unplanned_medical_or_dental",
    "illness_or_gp_visit": "unplanned_medical_or_dental",
    "medical_visit_or_visa_renewal": "unplanned_medical_or_dental",
    "medical_visit_or_policy_renewal": "unplanned_medical_or_dental",
    "term_time_employment": "student_employed_term_time",
    "academic_term": "student_employed_term_time",
    "academic_term_work": "student_employed_term_time",
    "academic_session_work": "student_employed_term_time",
    "student_employment": "student_employed_term_time",
    "student_job_opportunity": "student_employed_term_time",
    "diaspora_family_ties": "has_diaspora_family_ties",
    "prior_emergency_tax": "prior_emergency_tax",
    "prior_tax_class_vi": "prior_emergency_tax",
    "tax_year_reconciliation": "tax_year_end",
    "partial_tax_year_work": "tax_year_end",
    "active_job_search": "active_job_search",
    "job_search": "active_job_search",
    "job_search_in_dubai": "active_job_search",
    "job_search_dublin": "active_job_search",
    "job_search_kigali": "active_job_search",
    "professional_job_search": "active_job_search",
    "active_networking": "active_job_search",
    "active_work_progression": "active_payroll",
    "active_payroll": "active_payroll",
    "enrolled_student": "enrolled_student",
    "enrolled_uk_student": "enrolled_student",
    "enrolled_ontario_student": "enrolled_student",
    "enrolled_german_university": "enrolled_student",
    "enrolled_us_graduate_student": "enrolled_student",
    "enrolled_dubai_student": "enrolled_student",
    "enrolled_kigali_student": "enrolled_student",
    "stamp2_student": "enrolled_student",
    "semester_tuition_cycle": "enrolled_student",
    "healthcare_setup": "needs_healthcare_setup",
    "retail_setup": "initial_household_setup",
    "cra_tax_filed": "tax_return_filed",
    "income_within_credit_band": "eligible_tax_credit_band",
    "post_anmeldung": "anmeldung_completed",
    "long_term_berlin_lease": "has_private_tenancy",
    "standard_german_lease": "has_private_tenancy",
    "residence_permit_setup": "pending_residence_permit",
    "blocked_account_holder": "has_blocked_account",
    "apartment_lease_application": "private_tenancy_search",
    "house_hunting": "private_tenancy_search",
    "kigali_housing_search": "private_tenancy_search",
    "sydney_lease_signing": "has_private_tenancy",
    "independent_apartment_lease": "has_private_tenancy",
    "apartment_move_in": "has_private_tenancy",
    "work_authorized_newcomer": "has_work_authorization",
    "pre_graduation_or_opt": "pre_graduation_opt_window",
    "active_texas_payroll": "active_payroll",
    "active_uae_payroll": "active_payroll",
    "regular_irish_payroll": "active_payroll",
    "uae_employment_active": "active_payroll",
    "ejari_registered": "has_ejari",
    "unemployed_job_hunter": "unemployed_job_hunter",
    "first_time_dublin_registration": "pending_residence_permit",
    "paye_tax_paid": "paye_tax_paid",
    "rtb_registered_tenancy": "has_private_tenancy",
    "casual_employment_offer": "casual_employment",
    "australian_tax_withheld": "paye_tax_paid",
    "merit_review_or_pr_grant": "merit_or_pr_milestone",
    "long_term_stay": "pending_residence_permit",
    "residence_permit_approved": "residence_permit_approved",
    "consulting_opportunity": "consulting_eligible",
}


def build_trigger_spec(legacy_triggers: Sequence[str]) -> TriggerSpec:
    """Convert legacy trigger strings deterministically into a validated TriggerSpec."""
    min_m = 1
    max_m = 12
    cal_months: List[int] = []
    req_flags: List[str] = []

    for token in legacy_triggers:
        if token in _MONTH_RANGE_TRIGGERS:
            lo, hi = _MONTH_RANGE_TRIGGERS[token]
            min_m = max(min_m, lo)
            max_m = min(max_m, hi)
        elif token in _CALENDAR_MONTH_TRIGGERS:
            for m in _CALENDAR_MONTH_TRIGGERS[token]:
                if m not in cal_months:
                    cal_months.append(m)
        elif token in _LEGACY_FLAG_MAP:
            flag = _LEGACY_FLAG_MAP[token]
            if flag not in req_flags:
                req_flags.append(flag)
        else:
            raise ValueError(f"Unmapped legacy trigger token: {token!r}")

    return TriggerSpec(
        min_month=min_m,
        max_month=max_m,
        calendar_months=cal_months,
        required_flags=req_flags,
    )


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


ChoiceTuple = Union[
    Tuple[Literal["A", "B", "C"], str, str, FinancialEffectType, Literal["increase", "decrease", "neutral"]],
    Tuple[
        Literal["A", "B", "C"],
        str,
        str,
        FinancialEffectType,
        Literal["increase", "decrease", "neutral"],
        List[str],
        Optional[str],
    ],
]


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
    triggers: Union[TriggerSpec, List[str]],
    effect_type: FinancialEffectType,
    currency: Optional[str],
    cost_status: CostVerificationStatus,
    basis_note: str,
    amount_min: Optional[float] = None,
    amount_max: Optional[float] = None,
    percentage_delta: Optional[float] = None,
    percentage_base: Optional[PercentageBase] = None,
    stress_dir: Literal["increase", "decrease", "mixed", "neutral"] = "increase",
    stress_intensity: Literal["low", "moderate", "high"] = "moderate",
    stress_note: str = "Adjusts newcomer mental load based on response choice.",
    recurring_future: bool = False,
    recurring_months: Optional[int] = None,
    recurring_desc: Optional[str] = None,
    duration: DurationType = "one_time",
    max_occurrences: int = 1,
    prerequisite_ids: Optional[List[str]] = None,
    mutually_exclusive_with: Optional[List[str]] = None,
    choices: Sequence[ChoiceTuple],
    follow_ups: Optional[List[str]] = None,
    regional_qualification: str,
    sources: List[SourceReference],
) -> ScenarioCandidate:
    trigger_spec = triggers if isinstance(triggers, TriggerSpec) else build_trigger_spec(triggers)

    built_choices: List[ScenarioChoice] = []
    for item in choices:
        if len(item) == 5:
            cid, clabel, csum, ceff, cstress = item
            c_fups: List[str] = []
            c_flag: Optional[str] = None
        else:
            cid, clabel, csum, ceff, cstress, c_fups, c_flag = item
        built_choices.append(
            ScenarioChoice(
                id=cid,
                label=clabel,
                summary=csum,
                financial_effect_type=ceff,
                stress_direction=cstress,
                follow_up_ids=c_fups,
                triggers_flag=c_flag,
            )
        )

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
        trigger_conditions=trigger_spec,
        financial_effect=FinancialEffect(
            effect_type=effect_type,
            currency_code=currency,
            cost_status=cost_status,
            amount_min=amount_min,
            amount_max=amount_max,
            percentage_delta=percentage_delta,
            percentage_base=percentage_base,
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
        max_occurrences=max_occurrences,
        prerequisite_ids=prerequisite_ids or [],
        mutually_exclusive_with=mutually_exclusive_with or [],
        available_choices=built_choices,
        follow_up_conditions=follow_ups or [],
        regional_qualification=regional_qualification,
        source_references=sources,
        last_verified_at=VERIFIED_DATE,
    )
