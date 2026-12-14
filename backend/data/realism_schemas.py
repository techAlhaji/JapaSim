from __future__ import annotations

from typing import Dict, List, Literal, Optional
from pydantic import BaseModel, Field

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
    basis_note: str = Field(..., min_length=5)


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


class ScenarioCandidate(BaseModel):
    """
    Reusable Stage 7A scenario candidate schema designed to support future
    multi-event scheduling and cross-month follow-up chains in Stage 7B.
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
    trigger_conditions: List[str] = Field(..., min_length=1)
    financial_effect: FinancialEffect
    stress_effect: StressEffect
    recurring_effect: RecurringEffect
    duration: DurationType
    available_choices: List[ScenarioChoice] = Field(..., min_length=2, max_length=3)
    follow_up_conditions: List[str] = Field(default_factory=list)
    regional_qualification: str = Field(..., min_length=5)
    source_references: List[SourceReference] = Field(..., min_length=1)
    last_verified_at: str = Field(..., pattern=r"^\d{4}-\d{2}-\d{2}$")
