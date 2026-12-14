from __future__ import annotations

from typing import List, Literal, Optional
from pydantic import BaseModel, Field, model_validator

PathwayTag = Literal["student", "job_hunter", "relocating_with_job"]
LikelihoodClass = Literal["common", "conditional", "exceptional"]
ScenarioSeverity = Literal["low", "moderate", "high", "critical"]
ScenarioCategory = Literal[
    "financial",
    "administrative",
    "employment_education",
    "social_personal",
    "positive_opportunity",
]
FinancialEffectType = Literal[
    "one_time_expense",
    "recurring_expense",
    "one_time_income",
    "recurring_income",
    "percentage_change",
    "non_financial",
]
PercentageBase = Literal[
    "gross_monthly_income",
    "net_monthly_income",
    "monthly_burn",
    "taxable_spending",
    "upfront_costs",
    "fx_transfer_amount",
]
CostVerificationStatus = Literal[
    "verified_official",
    "estimate_range",
    "research_pending",
    "not_applicable",
]
DurationType = Literal["one_time", "multi_month", "recurring", "ongoing"]
ApplicabilityStatus = Literal["mandatory", "conditional", "optional"]


class SourceReference(BaseModel):
    """Authoritative or secondary source citation for a researched fact or scenario."""

    authority: str = Field(..., min_length=2)
    title: str = Field(..., min_length=2)
    url: str = Field(..., pattern=r"^https://")
    source_tier: Literal["official", "secondary"] = "official"
    verified_at: str = Field(..., pattern=r"^\d{4}-\d{2}-\d{2}$")


class CurrencySpec(BaseModel):
    """Centralized ISO 4217 currency metadata and locale formatting rules."""

    iso_code: str = Field(..., pattern=r"^[A-Z]{3}$")
    iso_numeric: str = Field(..., pattern=r"^\d{3}$")
    currency_name: str = Field(..., min_length=2)
    countries: List[str] = Field(..., min_length=1)
    destination_ids: List[str] = Field(default_factory=list)
    symbol: str = Field(..., min_length=1)
    symbol_position: Literal["prefix", "suffix"] = "prefix"
    symbol_space: bool = False
    display_convention: str = Field(..., min_length=4)
    major_unit: str = Field(..., min_length=2)
    minor_unit: Optional[str] = None
    minor_unit_factor: Optional[int] = Field(default=None, ge=1)
    decimal_precision: int = Field(..., ge=0, le=4)
    thousands_separator: str = Field(..., min_length=1, max_length=2)
    decimal_separator: str = Field(..., min_length=1, max_length=2)
    locale: str = Field(..., min_length=2)
    banknote_denominations: List[str] = Field(default_factory=list)
    coin_denominations: List[str] = Field(default_factory=list)
    cash_handling_note: str = Field(..., min_length=4)
    source: SourceReference


class TerminologyEntry(BaseModel):
    """Verified local abbreviation, administrative term, or obsolete-term record."""

    id: str = Field(..., min_length=3)
    country_code: str = Field(..., pattern=r"^[A-Z]{2}$")
    destination_id: str = Field(..., min_length=2)
    term: str = Field(..., min_length=1)
    full_meaning: str = Field(..., min_length=2)
    plain_english: str = Field(..., min_length=10)
    nigerian_context: str = Field(..., min_length=10)
    applies_to: List[PathwayTag] = Field(..., min_length=1)
    when_encountered: str = Field(..., min_length=5)
    applicability: ApplicabilityStatus
    eligibility_qualification: str = Field(..., min_length=5)
    is_obsolete: bool = False
    replaced_by: Optional[str] = None
    source: SourceReference


class TriggerSpec(BaseModel):
    """Structured, deterministic trigger specification for Stage 7B scheduling."""

    min_month: int = Field(default=1, ge=1, le=12)
    max_month: int = Field(default=12, ge=1, le=12)
    calendar_months: List[int] = Field(default_factory=list)
    required_flags: List[str] = Field(default_factory=list)
    excluded_flags: List[str] = Field(default_factory=list)
    pathway_overrides: List[PathwayTag] = Field(default_factory=list)

    @model_validator(mode="after")
    def _validate_trigger_spec(self) -> "TriggerSpec":
        if self.min_month > self.max_month:
            raise ValueError(
                f"min_month ({self.min_month}) cannot exceed max_month ({self.max_month})."
            )
        for month in self.calendar_months:
            if month < 1 or month > 12:
                raise ValueError(f"calendar_months value {month} must be between 1 and 12.")
        overlap = set(self.required_flags) & set(self.excluded_flags)
        if overlap:
            raise ValueError(
                f"Trigger flags cannot be both required and excluded: {sorted(overlap)}."
            )
        return self


class FinancialEffect(BaseModel):
    """
    Explicit financial consequence model.
    Never requires fabricated numbers: when authoritative costs vary widely or are
    unverified, set cost_status='research_pending' and leave numeric bounds None.
    """

    effect_type: FinancialEffectType
    currency_code: Optional[str] = Field(default=None, pattern=r"^[A-Z]{3}$")
    cost_status: CostVerificationStatus
    amount_min: Optional[float] = None
    amount_max: Optional[float] = None
    percentage_delta: Optional[float] = None
    percentage_base: Optional[PercentageBase] = None
    basis_note: str = Field(..., min_length=5)

    @model_validator(mode="after")
    def _validate_financial_effect(self) -> "FinancialEffect":
        if self.effect_type == "percentage_change":
            if self.percentage_base is None:
                raise ValueError(
                    "percentage_change financial effects must declare an explicit percentage_base."
                )
            if self.cost_status == "verified_official" and self.percentage_delta is None:
                raise ValueError(
                    "verified_official percentage_change effects must provide percentage_delta."
                )
        else:
            if self.percentage_base is not None or self.percentage_delta is not None:
                raise ValueError(
                    f"Non-percentage effect '{self.effect_type}' must not set percentage_base or percentage_delta."
                )

        if self.cost_status in ("research_pending", "not_applicable"):
            if self.amount_min is not None or self.amount_max is not None:
                raise ValueError(
                    f"cost_status='{self.cost_status}' must not carry fabricated amount_min/amount_max."
                )

        if self.amount_min is not None and self.amount_max is not None:
            if self.amount_min > self.amount_max:
                raise ValueError("amount_min cannot exceed amount_max.")

        return self


class StressEffect(BaseModel):
    direction: Literal["increase", "decrease", "mixed", "neutral"]
    intensity: Literal["low", "moderate", "high"]
    note: str = Field(..., min_length=5)


class RecurringEffect(BaseModel):
    applies_to_future_months: bool = False
    months_affected: Optional[int] = Field(default=None, ge=1, le=12)
    description: Optional[str] = None


class ScenarioChoice(BaseModel):
    id: Literal["A", "B", "C"]
    label: str = Field(..., min_length=3)
    summary: str = Field(..., min_length=5)
    financial_effect_type: FinancialEffectType
    stress_direction: Literal["increase", "decrease", "neutral"]
    follow_up_ids: List[str] = Field(default_factory=list)
    triggers_flag: Optional[str] = None


class ScenarioCandidate(BaseModel):
    """
    Reusable Stage 7A scenario candidate schema with strict recurrence,
    trigger, dependency, and percentage-base invariants for Stage 7B.
    """

    id: str = Field(..., min_length=5)
    country_code: str = Field(..., pattern=r"^[A-Z]{2}$")
    destination_id: str = Field(..., min_length=2)
    title: str = Field(..., min_length=5)
    description: str = Field(..., min_length=20)
    category: ScenarioCategory
    affected_pathways: List[PathwayTag] = Field(..., min_length=1)
    likelihood_class: LikelihoodClass
    severity: ScenarioSeverity
    trigger_conditions: TriggerSpec
    financial_effect: FinancialEffect
    stress_effect: StressEffect
    recurring_effect: RecurringEffect
    duration: DurationType
    max_occurrences: int = Field(default=1, ge=1, le=12)
    prerequisite_ids: List[str] = Field(default_factory=list)
    mutually_exclusive_with: List[str] = Field(default_factory=list)
    available_choices: List[ScenarioChoice] = Field(..., min_length=2, max_length=3)
    follow_up_conditions: List[str] = Field(default_factory=list)
    regional_qualification: str = Field(..., min_length=5)
    source_references: List[SourceReference] = Field(..., min_length=1)
    last_verified_at: str = Field(..., pattern=r"^\d{4}-\d{2}-\d{2}$")

    @model_validator(mode="after")
    def _validate_scenario_invariants(self) -> "ScenarioCandidate":
        eff = self.financial_effect.effect_type
        applies_future = self.recurring_effect.applies_to_future_months

        # 1. Recurring income/expense must carry recurring duration & future-month semantics
        if eff in ("recurring_expense", "recurring_income"):
            if self.duration == "one_time":
                raise ValueError(
                    f"{self.id}: effect_type='{eff}' cannot have duration='one_time'."
                )
            if not applies_future:
                raise ValueError(
                    f"{self.id}: effect_type='{eff}' must set recurring_effect.applies_to_future_months=True."
                )

        # 2. One-time financial effects must not be marked as applying to future months
        if eff in ("one_time_expense", "one_time_income") and applies_future:
            raise ValueError(
                f"{self.id}: one-time effect '{eff}' cannot set applies_to_future_months=True."
            )

        # 3. Recurring/ongoing financial scenarios must not silently disable future-month application
        if self.duration in ("recurring", "ongoing") and eff not in (
            "non_financial",
            "one_time_expense",
            "one_time_income",
        ):
            if not applies_future:
                raise ValueError(
                    f"{self.id}: duration='{self.duration}' with financial effect '{eff}' "
                    f"must set recurring_effect.applies_to_future_months=True."
                )

        # 4. If applies_to_future_months is True, duration cannot be one_time
        if applies_future and self.duration == "one_time":
            raise ValueError(
                f"{self.id}: applies_to_future_months=True is incompatible with duration='one_time'."
            )

        # 5. Dependency & exclusion integrity (no self-references or contradictions)
        if self.id in self.prerequisite_ids:
            raise ValueError(f"{self.id}: scenario cannot list itself in prerequisite_ids.")
        if self.id in self.mutually_exclusive_with:
            raise ValueError(f"{self.id}: scenario cannot list itself in mutually_exclusive_with.")
        if self.id in self.follow_up_conditions:
            raise ValueError(f"{self.id}: scenario cannot list itself in follow_up_conditions.")

        contradictory = set(self.prerequisite_ids) & set(self.mutually_exclusive_with)
        if contradictory:
            raise ValueError(
                f"{self.id}: scenarios cannot be both prerequisites and mutually exclusive: "
                f"{sorted(contradictory)}."
            )

        for choice in self.available_choices:
            if self.id in choice.follow_up_ids:
                raise ValueError(
                    f"{self.id}: choice '{choice.id}' cannot reference its own scenario in follow_up_ids."
                )

        return self
