from __future__ import annotations

from typing import Dict, List, Literal, Optional
from pydantic import BaseModel, Field, field_validator

PathwayType = Literal["student", "job_hunter", "relocating_with_job"]
LanguageType = Literal["english", "pidgin"]
SimulationStatus = Literal["active", "survived", "game_over_broke", "game_over_burnout"]
SeverityType = Literal["moderate", "high", "critical"]


class BreakdownItem(BaseModel):
    label: str
    amount: float


class LLMResolvedDestination(BaseModel):
    """Structured schema returned by Gemini when profiling any custom city/country."""

    city_name: str = Field(description="Clean city name, e.g. 'Lisbon' or 'Doha'")
    country: str = Field(description="Clean country name, e.g. 'Portugal' or 'Qatar'")
    airport_code: str = Field(description="3-letter IATA airport code for the city, e.g. 'LIS', 'DOH', 'NRT'")
    flag_emoji: str = Field(description="Country flag emoji, e.g. '🇵🇹'")
    currency_code: str = Field(description="3-letter ISO currency code, e.g. 'EUR', 'QAR', 'JPY'")
    currency_symbol: str = Field(description="Short currency symbol, e.g. '€', 'QR ', '¥'")
    fx_rate_to_ngn: float = Field(description="Realistic Nigerian Naira (NGN) equivalent for 1 unit of local currency")
    upfront_items: List[BreakdownItem] = Field(
        description="3 realistic upfront Day-1 landing costs in local currency: flight from Lagos, local rent deposit/bond, and visa/winter/arrival setup"
    )
    monthly_items: List[BreakdownItem] = Field(
        description="4 to 5 realistic lean immigrant monthly living expenses in local currency: shared/modest rent, utilities/internet, groceries, transit, healthcare/statutory"
    )
    student_monthly_income: float = Field(
        description="Realistic net monthly part-time student earnings under local visa work-hour limits in local currency"
    )
    job_hunter_survival_income: float = Field(
        description="Realistic net monthly gig/survival income while hunting for full-time work in local currency"
    )
    skilled_worker_net_income: float = Field(
        description="Realistic net monthly take-home salary after tax for a newly relocated mid-level professional in local currency"
    )
    visa_notes: str = Field(
        description="1 concise sentence highlighting local visa, deposit, tax, or cost-of-living reality for Nigerians relocating there"
    )


class DestinationProfile(BaseModel):
    id: str
    city_name: str
    country: str
    airport_code: str
    flag_emoji: str
    currency_code: str
    currency_symbol: str
    fx_rate: float = Field(..., gt=0)
    upfront_cost_local: float = Field(..., ge=0)
    upfront_breakdown: Dict[str, float]
    monthly_burn_local: float = Field(..., ge=0)
    monthly_breakdown: Dict[str, float]
    pathway_income: Dict[str, float]
    visa_notes: str
    is_custom: bool = False


class DemoPreset(BaseModel):
    id: str
    badge: str
    title: str
    subtitle: str
    destination: str
    starting_naira: float
    pathway: PathwayType
    language: LanguageType = "english"


class SearchableCitySummary(BaseModel):
    id: str
    city_name: str
    country: str
    airport_code: str
    flag_emoji: str
    currency_code: str


class CitiesCatalogResponse(BaseModel):
    featured_cities: List[DestinationProfile]
    presets: List[DemoPreset]
    supports_custom_destination: bool = True
    searchable_cities: List[SearchableCitySummary] = Field(default_factory=list)
    total_verified_countries: int = 0


class ResolveDestinationRequest(BaseModel):
    destination: str = Field(..., min_length=2, max_length=120)

    @field_validator("destination")
    @classmethod
    def _strip_and_validate_destination(cls, value: str) -> str:
        cleaned = value.strip()
        if len(cleaned) < 2:
            raise ValueError("Destination must contain at least 2 non-whitespace characters.")
        return cleaned


class ActiveRecurringEffect(BaseModel):
    """Persistent recurring income, expense, or expense-reduction registered by a scenario decision."""

    id: str
    source_event_id: str
    label: str
    effect_type: Literal["recurring_expense", "recurring_income", "recurring_expense_reduction"]
    amount_local: float = Field(..., ge=0)
    start_month: int = Field(..., ge=1, le=13)
    end_month: Optional[int] = Field(default=None, ge=1, le=12)
    active: bool = True


class MonthEventSummary(BaseModel):
    """Structured summary of an individual resolved event within a multi-event month."""

    event_id: Optional[str] = None
    event_title: str
    category: str
    choice_label: str
    cost_delta_local: float = 0.0
    recurring_income_delta_local: float = 0.0
    recurring_expense_delta_local: float = 0.0
    is_refundable_deposit: bool = False
    stress_delta: int = 0


class ChoiceOption(BaseModel):
    id: Literal["A", "B", "C"]
    label: str
    description: str
    cost_delta: float = Field(
        description="Immediate cash impact in local currency. Negative means expense/loss, positive means extra cash earned."
    )
    recurring_income_delta: float = Field(
        default=0.0,
        description="Permanent or multi-month change to monthly recurring net income in local currency.",
    )
    recurring_expense_delta: float = Field(
        default=0.0,
        description="Recurring monthly expense addition in local currency starting from the next month.",
    )
    recurring_months: Optional[int] = Field(
        default=None,
        ge=1,
        le=12,
        description="Optional duration in months for temporary recurring effects (None means ongoing).",
    )
    is_refundable_deposit: bool = Field(
        default=False,
        description="True when a negative cost_delta represents a refundable tenancy/utility deposit.",
    )
    stress_delta: int = Field(
        description="Immediate change to stress meter (-25 to +35). Positive increases stress, negative relieves stress."
    )
    outcome_note: str = Field(
        description="Short 1-sentence outcome log shown after user picks this option."
    )
    follow_up_ids: List[str] = Field(default_factory=list)
    triggers_flag: Optional[str] = None


class LLMShockPayload(BaseModel):
    """Structured schema requested from Gemini for each monthly shock event."""

    title: str
    category: Literal[
        "Housing & Bills",
        "Visa & Bureaucracy",
        "FX & Black Tax",
        "Work & Hustle",
        "Weather & Health",
        "Social & Survival",
    ]
    severity: SeverityType
    narrative: str
    agent_brain_context: str
    choices: List[ChoiceOption]


class ShockEvent(BaseModel):
    event_id: Optional[str] = None
    month: int
    title: str
    category: str
    severity: SeverityType
    narrative: str
    agent_brain_context: str
    choices: List[ChoiceOption]
    source_authorities: List[str] = Field(default_factory=list)


class MonthSnapshot(BaseModel):
    month: int
    label: str
    balance_local: float
    balance_naira: float
    stress: int
    event_title: str
    choice_label: str
    net_delta_local: float
    events: List[MonthEventSummary] = Field(default_factory=list)


class SimulationState(BaseModel):
    city_id: str
    city_name: str
    country: str
    airport_code: str
    flag_emoji: str
    currency_code: str
    currency_symbol: str
    fx_rate: float = Field(..., gt=0)
    visa_notes: str = ""
    pathway: PathwayType
    language: LanguageType
    month: int = Field(..., ge=1, le=12)
    starting_naira: float = Field(..., gt=0)
    starting_local: float = Field(..., gt=0)
    upfront_cost_local: float = Field(..., ge=0)
    upfront_breakdown: Dict[str, float]
    balance_local: float
    balance_naira: float
    monthly_burn_local: float = Field(..., ge=0)
    monthly_breakdown: Dict[str, float]
    monthly_income_local: float = Field(..., ge=0)
    stress: int = Field(..., ge=0, le=100)
    status: SimulationStatus
    drain_by_category: Dict[str, float]
    seen_event_titles: List[str] = Field(default_factory=list, max_length=48)
    history: List[MonthSnapshot] = Field(default_factory=list, max_length=20)
    current_event: Optional[ShockEvent] = None
    # Stage 7B deterministic multi-event fields (all optional with safe defaults for backward compatibility)
    simulation_seed: int = 0
    start_calendar_month: int = Field(default=1, ge=1, le=12)
    max_events_per_month: int = Field(default=2, ge=0, le=4)
    state_flags: List[str] = Field(default_factory=list, max_length=64)
    active_recurring_effects: List[ActiveRecurringEffect] = Field(default_factory=list, max_length=32)
    event_occurrences: Dict[str, int] = Field(default_factory=dict)
    resolved_event_ids: List[str] = Field(default_factory=list, max_length=64)
    pending_follow_up_ids: List[str] = Field(default_factory=list, max_length=32)
    refundable_deposits_local: float = Field(default=0.0, ge=0)
    month_events: List[ShockEvent] = Field(default_factory=list, max_length=6)
    current_event_index: int = Field(default=0, ge=0)
    month_event_delta_local: float = 0.0
    month_event_summaries: List[str] = Field(default_factory=list, max_length=8)
    month_resolved_events: List[MonthEventSummary] = Field(default_factory=list, max_length=8)


class StartSimulationRequest(BaseModel):
    destination: str = Field(..., min_length=2, max_length=120)
    starting_naira: float = Field(..., gt=500_000, le=500_000_000)
    pathway: PathwayType
    language: LanguageType = "english"
    resolved_profile: Optional[DestinationProfile] = None
    simulation_seed: Optional[int] = None
    start_calendar_month: int = Field(default=1, ge=1, le=12)
    max_events_per_month: int = Field(default=2, ge=0, le=4)

    @field_validator("destination")
    @classmethod
    def _strip_and_validate_destination(cls, value: str) -> str:
        cleaned = value.strip()
        if len(cleaned) < 2:
            raise ValueError("Destination must contain at least 2 non-whitespace characters.")
        return cleaned


class StepSimulationRequest(BaseModel):
    state: SimulationState
    choice_id: Literal["A", "B", "C"]


class TurnResponse(BaseModel):
    state: SimulationState
    last_step_summary: Optional[str] = None


class LLMVerdictPayload(BaseModel):
    verdict_text: str = Field(
        description="2 to 4 punchy, brutally honest, culturally resonant sentences analyzing why the user survived or wiped out, in the requested language (Plain English or authentic Nigerian Pidgin)."
    )
    survival_tips: List[str] = Field(
        description="Exactly 3 sharp, specific financial relocation takeaways tailored to this destination city/country and visa pathway."
    )


class VerdictRequest(BaseModel):
    state: SimulationState


class VerdictResponse(BaseModel):
    status: Literal["survived", "game_over_broke", "game_over_burnout"]
    headline: str
    subheadline: str
    months_completed: int
    final_balance_local: float
    final_balance_naira: float
    final_stress: int
    biggest_money_drain_label: str
    biggest_money_drain_local: float
    biggest_money_drain_naira: float
    verdict_text: str
    survival_tips: List[str]
    recommended_extra_naira_buffer: float
