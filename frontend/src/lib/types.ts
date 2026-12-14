export type PathwayType = "student" | "job_hunter" | "relocating_with_job";
export type LanguageType = "english" | "pidgin";
export type SimulationStatus =
  | "active"
  | "survived"
  | "game_over_broke"
  | "game_over_burnout";
export type SeverityType = "moderate" | "high" | "critical";

export interface DestinationProfile {
  id: string;
  city_name: string;
  country: string;
  airport_code: string;
  flag_emoji: string;
  currency_code: string;
  currency_symbol: string;
  fx_rate: number;
  upfront_cost_local: number;
  upfront_breakdown: Record<string, number>;
  monthly_burn_local: number;
  monthly_breakdown: Record<string, number>;
  pathway_income: Record<string, number>;
  visa_notes: string;
  is_custom: boolean;
}

export interface DemoPreset {
  id: string;
  badge: string;
  title: string;
  subtitle: string;
  destination: string;
  starting_naira: number;
  pathway: PathwayType;
  language: LanguageType;
}

export interface CitiesCatalogResponse {
  featured_cities: DestinationProfile[];
  presets: DemoPreset[];
  supports_custom_destination: boolean;
}

export interface ChoiceOption {
  id: "A" | "B" | "C";
  label: string;
  description: string;
  cost_delta: number;
  recurring_income_delta: number;
  stress_delta: number;
  outcome_note: string;
}

export interface ShockEvent {
  month: number;
  title: string;
  category: string;
  severity: SeverityType;
  narrative: string;
  agent_brain_context: string;
  choices: ChoiceOption[];
}

export interface MonthSnapshot {
  month: number;
  label: string;
  balance_local: number;
  balance_naira: number;
  stress: number;
  event_title: string;
  choice_label: string;
  net_delta_local: number;
}

export interface SimulationState {
  city_id: string;
  city_name: string;
  country: string;
  airport_code: string;
  flag_emoji: string;
  currency_code: string;
  currency_symbol: string;
  fx_rate: number;
  visa_notes: string;
  pathway: PathwayType;
  language: LanguageType;
  month: number;
  starting_naira: number;
  starting_local: number;
  upfront_cost_local: number;
  upfront_breakdown: Record<string, number>;
  balance_local: number;
  balance_naira: number;
  monthly_burn_local: number;
  monthly_breakdown: Record<string, number>;
  monthly_income_local: number;
  stress: number;
  status: SimulationStatus;
  drain_by_category: Record<string, number>;
  seen_event_titles: string[];
  history: MonthSnapshot[];
  current_event: ShockEvent | null;
}

export interface TurnResponse {
  state: SimulationState;
  last_step_summary?: string | null;
}

export interface VerdictResponse {
  status: "survived" | "game_over_broke" | "game_over_burnout";
  headline: string;
  subheadline: string;
  months_completed: number;
  final_balance_local: number;
  final_balance_naira: number;
  final_stress: number;
  biggest_money_drain_label: string;
  biggest_money_drain_local: number;
  biggest_money_drain_naira: number;
  verdict_text: string;
  survival_tips: string[];
  recommended_extra_naira_buffer: number;
}
