"use client";

import React, { useEffect, useState } from "react";
import { motion, AnimatePresence } from "framer-motion";
import {
  ResponsiveContainer,
  ComposedChart,
  Area,
  Line,
  XAxis,
  YAxis,
  Tooltip,
  CartesianGrid,
  ReferenceLine,
} from "recharts";
import {
  Activity,
  AlertTriangle,
  ArrowDownRight,
  ArrowUpRight,
  BarChart3,
  Check,
  ChevronDown,
  ChevronUp,
  Flame,
  Loader2,
  PlaneTakeoff,
  Radio,
  Receipt,
  RotateCcw,
  Trophy,
  Wallet,
} from "lucide-react";
import { ChoiceOption, SimulationState } from "@/lib/types";
import { formatCurrency, formatNaira } from "@/lib/api";
import SafeImage from "@/components/SafeImage";

// Selective contextual imagery mapped strictly to existing shock categories
const SHOCK_IMAGE_MAP: Record<string, { src: string; alt: string }> = {
  "Housing & Bills": {
    src: "/images/shocks/housing-bills.webp",
    alt: "Dimly lit apartment table with rain-streaked night window and utility bill",
  },
  "Weather & Health": {
    src: "/images/shocks/weather-health.webp",
    alt: "Cold winter evening commuter bus stop under amber streetlights",
  },
  "Work & Hustle": {
    src: "/images/shocks/work-hustle.webp",
    alt: "Late-night laptop workspace beside a rain-streaked city window",
  },
  "FX & Black Tax": {
    src: "/images/shocks/fx-black-tax.webp",
    alt: "Glowing smartphone on a dark nightstand at 2 AM",
  },
};

interface SimulationDashboardProps {
  state: SimulationState;
  lastStepSummary?: string | null;
  isStepping: boolean;
  onSelectChoice: (choiceId: "A" | "B" | "C") => void;
  onReset: () => void;
}

const PATHWAY_LABELS: Record<SimulationState["pathway"], string> = {
  student: "Study Visa",
  job_hunter: "Job Hunter",
  relocating_with_job: "Sponsored Job",
};

export default function SimulationDashboard({
  state,
  lastStepSummary,
  isStepping,
  onSelectChoice,
  onReset,
}: SimulationDashboardProps) {
  const [showReceipt, setShowReceipt] = useState(false);
  const [mobileTab, setMobileTab] = useState<"dispatch" | "telemetry">(
    "dispatch"
  );
  const [pendingChoice, setPendingChoice] = useState<"A" | "B" | "C" | null>(
    null
  );

  // Reset pendingChoice whenever stepping completes/errors or month advances
  useEffect(() => {
    if (!isStepping) {
      setPendingChoice(null);
    }
  }, [isStepping, state.month]);

  // Switch back to dispatch view automatically when a new month begins on mobile
  useEffect(() => {
    setMobileTab("dispatch");
  }, [state.month]);

  const handlePick = (id: "A" | "B" | "C") => {
    if (isStepping) return;
    setPendingChoice(id);
    onSelectChoice(id);
  };

  // Keyboard shortcuts (A/B/C or 1/2/3) on desktop for crisp demo ergonomics
  useEffect(() => {
    const onKeyDown = (e: KeyboardEvent) => {
      if (isStepping || !state.current_event) return;
      const tag = (e.target as HTMLElement | null)?.tagName;
      if (tag === "INPUT" || tag === "TEXTAREA" || e.metaKey || e.ctrlKey || e.altKey) {
        return;
      }
      const k = e.key.toUpperCase();
      if (k === "A" || k === "1") handlePick("A");
      else if (k === "B" || k === "2") handlePick("B");
      else if (k === "C" || k === "3") handlePick("C");
    };
    window.addEventListener("keydown", onKeyDown);
    return () => window.removeEventListener("keydown", onKeyDown);
  });

  const currencyOpts = {
    currencyCode: state.currency_code,
    destinationId: state.city_id,
  };
  const fmtLocal = (val: number, compact = false) =>
    formatCurrency(val, state.currency_symbol, compact, currencyOpts);

  const activeRecsForMonth = (state.active_recurring_effects ?? []).filter(
    (e) =>
      e.active &&
      e.start_month <= state.month &&
      (e.end_month == null || state.month <= e.end_month)
  );
  const activeRecIncome = activeRecsForMonth.reduce(
    (sum, e) => (e.effect_type === "recurring_income" ? sum + e.amount_local : sum),
    0
  );
  const activeRecExpenseDelta = activeRecsForMonth.reduce((sum, e) => {
    if (e.effect_type === "recurring_expense") return sum + e.amount_local;
    if (e.effect_type === "recurring_expense_reduction") return sum - e.amount_local;
    return sum;
  }, 0);

  const effectiveMonthlyIncome = Math.max(
    0,
    state.monthly_income_local + activeRecIncome
  );
  const effectiveMonthlyBurn = Math.max(
    0,
    state.monthly_burn_local + activeRecExpenseDelta
  );
  const netMonthly = effectiveMonthlyIncome - effectiveMonthlyBurn;
  const runwayRatio =
    state.balance_local / Math.max(1, effectiveMonthlyBurn || state.monthly_burn_local);

  const balanceColor =
    runwayRatio <= 1.0
      ? "text-signal-red"
      : runwayRatio <= 2.0
      ? "text-signal-amber"
      : "text-signal-green-bright";

  const strainMeta =
    state.stress >= 80
      ? {
          label: "REDLINE · BP CRITICAL",
          text: "text-signal-red",
          segActive: "bg-signal-red",
        }
      : state.stress >= 55
      ? {
          label: "ELEVATED · BP RISING",
          text: "text-signal-amber",
          segActive: "bg-signal-amber",
        }
      : {
          label: "NOMINAL · STEADY",
          text: "text-signal-green-bright",
          segActive: "bg-signal-green-bright",
        };

  const event = state.current_event;
  const shockBanner = event ? SHOCK_IMAGE_MAP[event.category] : undefined;

  const severityConfig = {
    moderate: {
      bar: "bg-signal-amber",
      badge: "bg-signal-amber-tint text-amber-300 border-signal-amber-border",
      code: "ADVISORY · MODERATE",
    },
    high: {
      bar: "bg-orange-500",
      badge: "bg-orange-950/70 text-orange-300 border-orange-700/60",
      code: "CAUTION · HIGH IMPACT",
    },
    critical: {
      bar: "bg-signal-red",
      badge: "bg-signal-red-tint text-red-300 border-signal-red-border",
      code: "MASTER WARNING · CRITICAL",
    },
  }[event?.severity || "high"];

  const filledSegments = Math.round((Math.min(100, Math.max(0, state.stress)) / 100) * 20);

  return (
    <div className="min-h-screen bg-cockpit text-telemetry-bright pb-12">
      {/* Top Flight Vector Header */}
      <header className="bg-cockpit-bay/95 backdrop-blur-md border-b border-cockpit-bezel sticky top-0 z-30">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 h-15 py-3 flex items-center justify-between gap-3">
          <div className="flex items-center gap-3 min-w-0">
            <div className="w-9 h-9 rounded-lg bg-signal-naija border border-signal-green-bright/40 flex items-center justify-center text-white shrink-0">
              <PlaneTakeoff className="w-4 h-4" />
            </div>
            <div className="min-w-0">
              <div className="flex items-center gap-2 flex-wrap">
                <span className="font-mono text-xs font-bold text-signal-green-bright">
                  LOS ✈ {state.airport_code}
                </span>
                <span className="text-cockpit-bezel">•</span>
                <span className="font-display font-bold text-sm sm:text-base text-white truncate">
                  {state.flag_emoji} {state.city_name}, {state.country}
                </span>
                <span className="hidden sm:inline-block font-mono text-[11px] px-2 py-0.5 rounded bg-cockpit-elevated border border-cockpit-bezel text-telemetry-secondary">
                  {PATHWAY_LABELS[state.pathway]}
                </span>
                <span className="hidden md:inline-block font-mono text-[11px] px-2 py-0.5 rounded bg-cockpit border border-cockpit-bezel text-telemetry-muted">
                  {state.language === "pidgin" ? "🇳🇬 PIDGIN" : "🇬🇧 ENGLISH"}
                </span>
              </div>
              <p className="hidden sm:block font-mono text-[11px] text-telemetry-muted">
                Spot FX: 1 {state.currency_code} = ₦{state.fx_rate.toLocaleString()} ·
                Departure Capital: {formatNaira(state.starting_naira)}
              </p>
            </div>
          </div>

          <button
            type="button"
            onClick={onReset}
            disabled={isStepping}
            className="inline-flex items-center gap-1.5 px-3.5 py-2 rounded-lg bg-cockpit-elevated hover:bg-cockpit-hover border border-cockpit-bezel text-telemetry-bright font-semibold text-xs sm:text-sm transition disabled:opacity-50 shrink-0"
          >
            <RotateCcw className="w-3.5 h-3.5" />
            <span>Abort / New Plan</span>
          </button>
        </div>

        {/* Deliberate Mobile Compact Financial HUD Strip (< md) */}
        <div className="md:hidden border-t border-cockpit-bezel bg-cockpit/95 px-4 py-2.5 grid grid-cols-3 gap-2 font-mono">
          <div>
            <span className="text-[10px] text-telemetry-muted block">
              RUNWAY CASH
            </span>
            <span className={`text-sm font-bold tabular-nums ${balanceColor}`}>
              {fmtLocal(state.balance_local)}
            </span>
            <span className="text-[10px] text-telemetry-muted block tabular-nums">
              {formatNaira(state.balance_naira)}
            </span>
          </div>
          <div className="border-x border-cockpit-bezel px-2.5">
            <span className="text-[10px] text-telemetry-muted block">
              WAYPOINT
            </span>
            <span className="text-sm font-bold text-white">
              M{String(state.month).padStart(2, "0")} / 12
            </span>
            <span
              className={`text-[10px] block tabular-nums ${
                netMonthly >= 0 ? "text-signal-green-bright" : "text-signal-amber"
              }`}
            >
              {netMonthly >= 0 ? "+" : ""}
              {fmtLocal(netMonthly)}/m
            </span>
          </div>
          <div className="pl-1">
            <span className="text-[10px] text-telemetry-muted block">
              STRAIN / BP
            </span>
            <span className={`text-sm font-bold tabular-nums ${strainMeta.text}`}>
              {state.stress}%
            </span>
            <div
              role="progressbar"
              aria-label="Mobile stress level"
              aria-valuenow={state.stress}
              aria-valuemin={0}
              aria-valuemax={100}
              className="w-full h-1.5 bg-cockpit-subtle rounded-full overflow-hidden mt-1"
            >
              <div
                style={{ width: `${state.stress}%` }}
                className={`h-full ${strainMeta.segActive}`}
              />
            </div>
          </div>
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-4 sm:px-6 pt-5 space-y-5">
        {/* Desktop & Tablet 12-Waypoint Flight Plan Track with Subtle Inline SVG Flight-Route Texture */}
        <section className="relative overflow-hidden bg-cockpit-bay border border-cockpit-bezel rounded-2xl px-4 sm:px-5 py-3.5 shadow-bay">
          <svg
            aria-hidden="true"
            viewBox="0 0 1200 120"
            className="absolute inset-0 w-full h-full opacity-[0.07] pointer-events-none"
            preserveAspectRatio="none"
          >
            <path
              d="M 24 96 Q 600 -36 1176 96"
              fill="none"
              stroke="#19C370"
              strokeWidth="1.5"
              strokeDasharray="6 6"
            />
            <path
              d="M 24 108 Q 600 10 1176 108"
              fill="none"
              stroke="#8B97AD"
              strokeWidth="1"
              strokeDasharray="2 8"
            />
            <circle cx="24" cy="96" r="4" fill="#19C370" />
            <circle cx="1176" cy="96" r="4" fill="#F59E0B" />
          </svg>
          <div className="relative flex flex-wrap items-center justify-between gap-2 mb-3">
            <div className="flex items-center gap-2.5">
              <span className="font-mono text-xs uppercase tracking-widest text-telemetry-muted font-semibold">
                12-Month Waypoint Vector
              </span>
              <span className="font-mono text-xs font-bold px-2 py-0.5 rounded bg-signal-green-tint border border-signal-green-border text-signal-green-bright">
                MONTH {String(state.month).padStart(2, "0")} OF 12
              </span>
            </div>

            <button
              type="button"
              onClick={() => setShowReceipt((v) => !v)}
              aria-expanded={showReceipt}
              className="inline-flex items-center gap-1.5 font-mono text-xs font-semibold text-telemetry-secondary hover:text-signal-green-bright transition"
            >
              <Receipt className="w-3.5 h-3.5 text-signal-green-bright" />
              <span>
                Day-1 Deductions (-
                {fmtLocal(state.upfront_cost_local)})
              </span>
              {showReceipt ? (
                <ChevronUp className="w-3.5 h-3.5" />
              ) : (
                <ChevronDown className="w-3.5 h-3.5" />
              )}
            </button>
          </div>

          {/* 12 Waypoints */}
          <div
            role="progressbar"
            aria-label="12-month survival progress"
            aria-valuenow={state.month}
            aria-valuemin={1}
            aria-valuemax={12}
            className="grid grid-cols-6 sm:grid-cols-12 gap-1.5"
          >
            {Array.from({ length: 12 }).map((_, idx) => {
              const m = idx + 1;
              const cleared = m < state.month;
              const active = m === state.month;
              const isTouchdown = m === 12;
              return (
                <div
                  key={m}
                  className={`h-8 rounded-lg flex items-center justify-center font-mono text-xs font-bold border transition ${
                    cleared
                      ? "bg-signal-green-tint text-signal-green-bright border-signal-green-border"
                      : active
                      ? "bg-signal-amber-tint text-signal-amber border-signal-amber ring-1 ring-signal-amber/40"
                      : "bg-cockpit text-telemetry-dim border-cockpit-bezel"
                  }`}
                >
                  {cleared ? (
                    <Check className="w-3.5 h-3.5" />
                  ) : isTouchdown ? (
                    <span className="inline-flex items-center gap-1">
                      M12 <Trophy className="w-3 h-3 text-signal-amber" />
                    </span>
                  ) : (
                    `M${String(m).padStart(2, "0")}`
                  )}
                </div>
              );
            })}
          </div>

          {/* Collapsible Day-1 Landing Manifest */}
          <AnimatePresence>
            {showReceipt && (
              <motion.div
                initial={{ height: 0, opacity: 0 }}
                animate={{ height: "auto", opacity: 1 }}
                exit={{ height: 0, opacity: 0 }}
                className="overflow-hidden"
              >
                <div className="mt-3.5 pt-3.5 border-t border-cockpit-bezel grid grid-cols-1 sm:grid-cols-4 gap-2.5 font-mono text-xs">
                  <div className="bg-cockpit border border-cockpit-bezel rounded-xl p-3">
                    <p className="text-[10px] uppercase text-telemetry-muted">
                      Departure Capital
                    </p>
                    <p className="font-bold text-white mt-1 tabular-nums">
                      {formatNaira(state.starting_naira)} →{" "}
                      {fmtLocal(state.starting_local)}
                    </p>
                  </div>
                  {Object.entries(state.upfront_breakdown).map(([k, v]) => (
                    <div
                      key={k}
                      className="bg-cockpit border border-cockpit-bezel rounded-xl p-3"
                    >
                      <p className="text-[11px] font-sans text-telemetry-muted truncate">
                        {k}
                      </p>
                      <p className="font-bold text-red-400 mt-1 tabular-nums">
                        -{fmtLocal(v)}{" "}
                        <span className="text-telemetry-dim font-normal">
                          ({formatNaira(v * state.fx_rate)})
                        </span>
                      </p>
                    </div>
                  ))}
                </div>
              </motion.div>
            )}
          </AnimatePresence>
        </section>

        {/* Desktop / Tablet 3 Precision Financial Telemetry Modules (hidden on < md where sticky compact HUD runs) */}
        <section className="hidden md:grid md:grid-cols-3 gap-4">
          {/* Module 1: Liquid Runway (Naira + Destination Currency) */}
          <div className="bg-cockpit-bay border border-cockpit-bezel rounded-2xl p-5 shadow-bay flex flex-col justify-between">
            <div className="flex items-center justify-between">
              <span className="inline-flex items-center gap-2 font-mono text-xs uppercase tracking-wider text-telemetry-muted font-semibold">
                <Wallet className="w-4 h-4 text-signal-green-bright" />
                Available Bank Runway
              </span>
              <span className="font-mono text-xs px-2 py-0.5 rounded bg-cockpit border border-cockpit-bezel text-telemetry-secondary tabular-nums">
                {runwayRatio.toFixed(1)}x burn cover
              </span>
            </div>

            <motion.div
              key={state.balance_local}
              initial={{ opacity: 0.75, y: 2 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.18 }}
              className={`font-mono text-3xl lg:text-4xl font-bold tabular-nums my-2 ${balanceColor}`}
            >
              {fmtLocal(state.balance_local)}
            </motion.div>

            <div className="flex items-center justify-between font-mono text-xs">
              <span className="text-telemetry-secondary font-semibold tabular-nums">
                ≈ {formatNaira(state.balance_naira, false)}
              </span>
              {runwayRatio <= 1.2 && (
                <span className="px-2 py-0.5 rounded bg-signal-red-tint border border-signal-red-border text-red-300 font-bold">
                  LOW RESERVE
                </span>
              )}
            </div>
          </div>

          {/* Module 2: Monthly Net Baseline Flow */}
          <div className="bg-cockpit-bay border border-cockpit-bezel rounded-2xl p-5 shadow-bay flex flex-col justify-between">
            <div className="flex items-center justify-between">
              <span className="inline-flex items-center gap-2 font-mono text-xs uppercase tracking-wider text-telemetry-muted font-semibold">
                <Activity className="w-4 h-4 text-signal-green-bright" />
                Monthly Baseline Flow
              </span>
              <span className="font-mono text-xs text-telemetry-dim">
                Excl. shocks
              </span>
            </div>

            <div
              className={`font-mono text-3xl lg:text-4xl font-bold tabular-nums my-2 ${
                netMonthly >= 0 ? "text-signal-green-bright" : "text-signal-amber"
              }`}
            >
              {netMonthly >= 0 ? "+" : ""}
              {fmtLocal(netMonthly)}
              <span className="text-sm font-normal text-telemetry-muted">
                /mo
              </span>
            </div>

            <div className="flex items-center justify-between font-mono text-xs tabular-nums">
              <span className="text-signal-green-bright">
                In: +{fmtLocal(effectiveMonthlyIncome)}
              </span>
              <span className="text-red-400">
                Burn: -{fmtLocal(effectiveMonthlyBurn)}
              </span>
            </div>
          </div>

          {/* Module 3: 20-Segment Crew Strain / BP Gauge */}
          <div className="bg-cockpit-bay border border-cockpit-bezel rounded-2xl p-5 shadow-bay flex flex-col justify-between">
            <div className="flex items-center justify-between">
              <span className="inline-flex items-center gap-2 font-mono text-xs uppercase tracking-wider text-telemetry-muted font-semibold">
                <Flame
                  className={`w-4 h-4 ${
                    state.stress >= 75 ? "text-signal-red" : "text-signal-amber"
                  }`}
                />
                Strain / BP Index
              </span>
              <span className={`font-mono text-[11px] font-bold ${strainMeta.text}`}>
                {strainMeta.label}
              </span>
            </div>

            <div className="flex items-baseline justify-between my-2">
              <span
                className={`font-mono text-3xl lg:text-4xl font-bold tabular-nums ${strainMeta.text}`}
              >
                {state.stress}%
              </span>
              <span className="font-mono text-xs text-telemetry-muted">
                100% = Burnout Collapse
              </span>
            </div>

            <div
              role="progressbar"
              aria-label="Personal strain and burnout percentage"
              aria-valuenow={state.stress}
              aria-valuemin={0}
              aria-valuemax={100}
              className="grid grid-cols-20 gap-1"
              style={{ gridTemplateColumns: "repeat(20, minmax(0, 1fr))" }}
            >
              {Array.from({ length: 20 }).map((_, idx) => (
                <div
                  key={idx}
                  className={`h-2.5 rounded-xs transition-colors duration-200 ${
                    idx < filledSegments
                      ? strainMeta.segActive
                      : "bg-cockpit border border-cockpit-bezel"
                  }`}
                />
              ))}
            </div>
          </div>
        </section>

        {/* Deliberate Mobile View Switcher (< lg) */}
        <div
          role="tablist"
          aria-label="Mobile simulation views"
          className="lg:hidden grid grid-cols-2 gap-2 bg-cockpit-bay border border-cockpit-bezel rounded-xl p-1"
        >
          <button
            type="button"
            role="tab"
            aria-selected={mobileTab === "dispatch"}
            onClick={() => setMobileTab("dispatch")}
            className={`py-2.5 px-3 rounded-lg font-display font-bold text-xs sm:text-sm inline-flex items-center justify-center gap-2 transition ${
              mobileTab === "dispatch"
                ? "bg-signal-naija text-white"
                : "text-telemetry-muted hover:text-white"
            }`}
          >
            <Radio className="w-4 h-4" />
            Month {state.month} Dilemma
          </button>
          <button
            type="button"
            role="tab"
            aria-selected={mobileTab === "telemetry"}
            onClick={() => setMobileTab("telemetry")}
            className={`py-2.5 px-3 rounded-lg font-display font-bold text-xs sm:text-sm inline-flex items-center justify-center gap-2 transition ${
              mobileTab === "telemetry"
                ? "bg-cockpit-elevated text-white border border-cockpit-bezel"
                : "text-telemetry-muted hover:text-white"
            }`}
          >
            <BarChart3 className="w-4 h-4" />
            Chart &amp; Flight Log ({state.history.length})
          </button>
        </div>

        {/* Centerpiece Stage: Tactical Shock Dispatch (Left 7) + Flight Data Recorder (Right 5) */}
        <section className="grid grid-cols-1 lg:grid-cols-12 gap-6 items-start">
          {/* Left 7 Cols: Emotional & Interactive Centerpiece — Monthly Shock Event */}
          <div
            className={`lg:col-span-7 space-y-3.5 ${
              mobileTab === "telemetry" ? "hidden lg:block" : "block"
            }`}
          >
            {/* Last Turn Outcome Feedback */}
            {lastStepSummary && (
              <motion.div
                key={`${state.month}-${lastStepSummary}`}
                initial={{ opacity: 0, y: -6 }}
                animate={{ opacity: 1, y: 0 }}
                className="bg-signal-green-tint/80 border border-signal-green-border rounded-xl px-4 py-3 text-sm text-telemetry-bright flex items-start gap-2.5"
              >
                <span className="w-2 h-2 rounded-full bg-signal-green-bright shrink-0 mt-1.5" />
                <div>
                  <span className="font-mono text-xs uppercase tracking-wider text-signal-green-bright mr-2 font-semibold">
                    Log Update:
                  </span>
                  <span>{lastStepSummary}</span>
                </div>
              </motion.div>
            )}

            {event && (
              <AnimatePresence mode="wait">
                <motion.article
                  key={`dispatch-${state.month}-${event.title}`}
                  initial={{ opacity: 0, y: 12 }}
                  animate={{ opacity: 1, y: 0 }}
                  exit={{ opacity: 0, y: -8 }}
                  transition={{ duration: 0.2, ease: [0.22, 1, 0.36, 1] }}
                  className="bg-cockpit-bay border border-cockpit-bezel rounded-2xl overflow-hidden shadow-dispatch"
                >
                  {/* Top Avionics Severity Classification Bar */}
                  <div className={`h-1.5 w-full ${severityConfig.bar}`} />

                  {/* Selective Contextual Shock Event Banner (only for 4 high-impact visual categories) */}
                  {shockBanner && (
                    <div className="relative h-28 sm:h-36 w-full bg-cockpit overflow-hidden border-b border-cockpit-bezel/80">
                      <SafeImage
                        src={shockBanner.src}
                        alt={shockBanner.alt}
                        sizes="(max-width: 1024px) 100vw, 720px"
                        className="object-cover object-center opacity-85"
                      />
                      <div
                        aria-hidden="true"
                        className="absolute inset-0 bg-gradient-to-t from-cockpit-bay via-cockpit-bay/40 to-cockpit/25"
                      />
                    </div>
                  )}

                  <div className="p-5 sm:p-8">
                    {/* Dispatch Classification Metadata */}
                    <div className="flex flex-wrap items-center justify-between gap-2 mb-4">
                      <div className="flex items-center gap-2 flex-wrap">
                        <span className="px-2.5 py-1 rounded bg-cockpit border border-cockpit-bezel font-mono text-xs font-bold text-white">
                          MONTH {String(event.month).padStart(2, "0")} DISPATCH
                        </span>
                        {state.month_events && state.month_events.length > 1 && (
                          <span className="px-2.5 py-1 rounded bg-signal-green-tint border border-signal-green-border font-mono text-xs font-bold text-signal-green-bright">
                            EVENT {(state.current_event_index ?? 0) + 1} /{" "}
                            {state.month_events.length}
                          </span>
                        )}
                        <span className="px-2.5 py-1 rounded bg-cockpit-elevated border border-cockpit-bezel text-xs font-semibold text-telemetry-secondary">
                          {event.category}
                        </span>
                        <span className="hidden sm:inline-block font-mono text-[10px] uppercase tracking-wider text-telemetry-dim">
                          Illustrative Scenario
                        </span>
                      </div>

                      <span
                        className={`inline-flex items-center gap-1.5 px-2.5 py-1 rounded border font-mono text-[11px] font-bold ${severityConfig.badge}`}
                      >
                        <AlertTriangle className="w-3.5 h-3.5" />
                        {severityConfig.code}
                      </span>
                    </div>

                    {/* Shock Event Headline & Story */}
                    <h2 className="font-display text-2xl sm:text-3xl font-bold text-white tracking-tight leading-snug">
                      {event.title}
                    </h2>
                    <p className="text-base sm:text-[17px] text-telemetry-secondary leading-relaxed mt-3.5 mb-5">
                      {event.narrative}
                    </p>

                    {/* Active Telemetry Factors Strip */}
                    <div className="bg-cockpit border border-cockpit-bezel rounded-xl px-3.5 py-2.5 mb-6 flex items-center gap-2.5 text-xs font-mono text-telemetry-muted">
                      <Radio className="w-3.5 h-3.5 text-signal-green-bright shrink-0" />
                      <span className="truncate">
                        {event.agent_brain_context}
                      </span>
                    </div>

                    {/* 3 Tactical Survival Choices */}
                    <div className="space-y-3">
                      <div className="flex items-center justify-between font-mono text-xs uppercase tracking-wider text-telemetry-muted">
                        <span>Select Tactical Response</span>
                        <span className="hidden sm:inline text-telemetry-dim">
                          Keys [A / B / C] · Cash &amp; Strain Delta
                        </span>
                      </div>

                      {event.choices.map((choice: ChoiceOption) => {
                        const isSelectedLoading =
                          isStepping && pendingChoice === choice.id;
                        const nairaImpact = choice.cost_delta * state.fx_rate;

                        return (
                          <button
                            key={choice.id}
                            type="button"
                            onClick={() => handlePick(choice.id)}
                            disabled={isStepping}
                            className={`w-full text-left group rounded-xl p-4 sm:p-5 border transition-all ${
                              isSelectedLoading
                                ? "bg-signal-green-tint border-signal-green ring-1 ring-signal-green"
                                : "bg-cockpit hover:bg-cockpit-elevated border-cockpit-bezel hover:border-signal-green-bright"
                            } disabled:opacity-60 disabled:cursor-not-allowed`}
                          >
                            <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3.5">
                              {/* Choice Label & Consequence */}
                              <div className="flex items-start gap-3.5 min-w-0">
                                <div className="w-9 h-9 rounded-lg bg-cockpit-elevated group-hover:bg-signal-green group-hover:text-cockpit border border-cockpit-bezel group-hover:border-signal-green-bright flex items-center justify-center font-mono font-bold text-sm text-signal-green-bright shrink-0 mt-0.5 transition">
                                  {isSelectedLoading ? (
                                    <Loader2 className="w-4 h-4 animate-spin" />
                                  ) : (
                                    choice.id
                                  )}
                                </div>
                                <div className="min-w-0">
                                  <p className="font-display font-bold text-base sm:text-lg text-white group-hover:text-signal-green-bright transition">
                                    {choice.label}
                                  </p>
                                  <p className="text-sm text-telemetry-muted mt-0.5 leading-snug">
                                    {choice.description}
                                  </p>
                                </div>
                              </div>

                              {/* Financial & Strain Impact Chips — Clean Stacked Footer on Mobile, Right-Aligned on Desktop */}
                              <div className="flex flex-wrap sm:flex-nowrap items-center gap-2 shrink-0 pt-2.5 sm:pt-0 border-t sm:border-t-0 border-cockpit-bezel/70">
                                {/* Immediate Cash Impact (Local + Naira Context) */}
                                <span
                                  className={`inline-flex items-center gap-1 px-2.5 py-1.5 rounded-lg font-mono text-xs sm:text-sm font-bold border tabular-nums ${
                                    choice.cost_delta < 0
                                      ? "bg-signal-red-tint text-red-300 border-signal-red-border"
                                      : choice.cost_delta > 0
                                      ? "bg-signal-green-tint text-signal-green-bright border-signal-green-border"
                                      : "bg-cockpit-elevated text-telemetry-secondary border-cockpit-bezel"
                                  }`}
                                >
                                  {choice.cost_delta < 0 ? (
                                    <ArrowDownRight className="w-3.5 h-3.5" />
                                  ) : choice.cost_delta > 0 ? (
                                    <ArrowUpRight className="w-3.5 h-3.5" />
                                  ) : null}
                                  <span>
                                    {choice.cost_delta > 0 ? "+" : ""}
                                    {fmtLocal(choice.cost_delta)}
                                  </span>
                                  {choice.is_refundable_deposit &&
                                    choice.cost_delta < 0 && (
                                      <span className="text-[10px] font-mono uppercase tracking-wider px-1.5 py-0.5 rounded bg-cockpit border border-cockpit-bezel text-telemetry-secondary">
                                        Escrow
                                      </span>
                                    )}
                                  {choice.cost_delta !== 0 && (
                                    <span className="text-[11px] opacity-80 font-normal hidden xl:inline">
                                      ({nairaImpact > 0 ? "+" : ""}
                                      {formatNaira(nairaImpact)})
                                    </span>
                                  )}
                                </span>

                                {/* Recurring Income Modifier */}
                                {choice.recurring_income_delta !== 0 && (
                                  <span
                                    className={`inline-flex items-center px-2.5 py-1.5 rounded-lg font-mono text-xs sm:text-sm font-bold border tabular-nums ${
                                      choice.recurring_income_delta > 0
                                        ? "bg-signal-naija text-white border-signal-green-bright"
                                        : "bg-signal-red text-white border-red-400"
                                    }`}
                                  >
                                    {choice.recurring_income_delta > 0
                                      ? "+"
                                      : ""}
                                    {fmtLocal(choice.recurring_income_delta)}
                                    /mo
                                  </span>
                                )}

                                {/* Recurring Monthly Expense or Saving Modifier */}
                                {(choice.recurring_expense_delta ?? 0) !== 0 && (
                                  <span
                                    className={`inline-flex items-center px-2.5 py-1.5 rounded-lg font-mono text-xs font-bold border tabular-nums ${
                                      (choice.recurring_expense_delta ?? 0) < 0
                                        ? "bg-signal-green-tint text-signal-green-bright border-signal-green-border"
                                        : "bg-signal-red-tint text-red-300 border-signal-red-border"
                                    }`}
                                  >
                                    {(choice.recurring_expense_delta ?? 0) < 0
                                      ? `Save ${fmtLocal(
                                          Math.abs(
                                            choice.recurring_expense_delta ?? 0
                                          )
                                        )}/mo`
                                      : `-${fmtLocal(
                                          choice.recurring_expense_delta ?? 0
                                        )}/mo`}
                                  </span>
                                )}

                                {/* Strain Impact */}
                                <span
                                  className={`inline-flex items-center px-2.5 py-1.5 rounded-lg font-mono text-xs sm:text-sm font-bold border tabular-nums ${
                                    choice.stress_delta > 12
                                      ? "bg-signal-red-tint text-red-300 border-signal-red-border"
                                      : choice.stress_delta > 0
                                      ? "bg-signal-amber-tint text-amber-300 border-signal-amber-border"
                                      : "bg-signal-green-tint text-signal-green-bright border-signal-green-border"
                                  }`}
                                >
                                  {choice.stress_delta > 0 ? "+" : ""}
                                  {choice.stress_delta}% Strain
                                </span>
                              </div>
                            </div>
                          </button>
                        );
                      })}
                    </div>

                    {isStepping && (
                      <div className="mt-5 pt-4 border-t border-cockpit-bezel flex items-center justify-center gap-2.5 font-mono text-xs text-signal-green-bright">
                        <Loader2 className="w-4 h-4 animate-spin" />
                        <span>
                          Reconciling Month {String(state.month).padStart(2, "0")}{" "}
                          cashflow &amp; computing next waypoint...
                        </span>
                      </div>
                    )}
                  </div>
                </motion.article>
              </AnimatePresence>
            )}

            {!event && state.status === "active" && (
              <div className="bg-cockpit-bay border border-cockpit-bezel rounded-2xl p-6 sm:p-8 shadow-dispatch space-y-4">
                <span className="px-2.5 py-1 rounded bg-cockpit border border-cockpit-bezel font-mono text-xs font-bold text-signal-green-bright">
                  MONTH {String(state.month).padStart(2, "0")} · QUIET MONTH
                </span>
                <h2 className="font-display text-2xl font-bold text-white">
                  Routine Month — No Major Disruptions
                </h2>
                <p className="text-sm sm:text-base text-telemetry-secondary leading-relaxed">
                  No exceptional shocks triggered this month. Settle your
                  routine monthly living costs and recurring commitments to
                  advance to the next waypoint.
                </p>
                <button
                  type="button"
                  disabled={isStepping}
                  onClick={() => handlePick("A")}
                  className="inline-flex items-center justify-center gap-2 px-5 py-3 rounded-xl bg-signal-naija hover:bg-signal-naija-hover text-white font-display font-bold text-sm transition disabled:opacity-50"
                >
                  {isStepping ? (
                    <Loader2 className="w-4 h-4 animate-spin" />
                  ) : null}
                  Settle Month {String(state.month).padStart(2, "0")} &amp; Continue
                </button>
              </div>
            )}
          </div>

          {/* Right 5 Cols: Flight Data Recorder (Dual-Axis Chart + Black-Box Ledger) */}
          <div
            className={`lg:col-span-5 space-y-5 ${
              mobileTab === "dispatch" ? "hidden lg:block" : "block"
            }`}
          >
            {/* Dual-Axis Runway Altitude vs Strain Chart */}
            <div className="bg-cockpit-bay border border-cockpit-bezel rounded-2xl p-5 shadow-bay">
              <div className="flex items-center justify-between mb-4">
                <div>
                  <h3 className="font-display text-base font-bold text-white">
                    Flight Data Recorder
                  </h3>
                  <p className="font-mono text-xs text-telemetry-muted">
                    Runway Cash ({state.currency_code}) vs. Strain (%)
                  </p>
                </div>
                <div className="flex items-center gap-3 font-mono text-xs">
                  <span className="inline-flex items-center gap-1.5 text-signal-green-bright">
                    <span className="w-2.5 h-2.5 rounded-xs bg-signal-green-bright" />
                    Cash
                  </span>
                  <span className="inline-flex items-center gap-1.5 text-signal-amber">
                    <span className="w-2.5 h-2.5 rounded-xs bg-signal-amber" />
                    Strain
                  </span>
                </div>
              </div>

              <div className="h-56 w-full min-w-0">
                <ResponsiveContainer width="100%" height={224} minWidth={0}>
                  <ComposedChart
                    data={state.history}
                    margin={{ top: 8, right: 6, left: -10, bottom: 0 }}
                  >
                    <defs>
                      <linearGradient
                        id="runwayGreenGrad"
                        x1="0"
                        y1="0"
                        x2="0"
                        y2="1"
                      >
                        <stop
                          offset="5%"
                          stopColor="#19C370"
                          stopOpacity={0.3}
                        />
                        <stop
                          offset="95%"
                          stopColor="#19C370"
                          stopOpacity={0.01}
                        />
                      </linearGradient>
                    </defs>
                    <CartesianGrid
                      stroke="#1C2536"
                      strokeDasharray="3 3"
                      vertical={false}
                    />
                    <XAxis
                      dataKey="label"
                      tick={{ fill: "#8B97AD", fontSize: 11 }}
                      axisLine={{ stroke: "#253147" }}
                      tickLine={false}
                    />
                    <YAxis
                      yAxisId="left"
                      tick={{ fill: "#19C370", fontSize: 11 }}
                      axisLine={false}
                      tickLine={false}
                      tickFormatter={(v) => fmtLocal(Number(v), true)}
                    />
                    <YAxis
                      yAxisId="right"
                      orientation="right"
                      domain={[0, 100]}
                      tick={{ fill: "#F59E0B", fontSize: 11 }}
                      axisLine={false}
                      tickLine={false}
                      tickFormatter={(v) => `${v}%`}
                    />
                    <ReferenceLine
                      yAxisId="left"
                      y={0}
                      stroke="#EF4444"
                      strokeDasharray="4 4"
                    />
                    <Tooltip
                      contentStyle={{
                        backgroundColor: "#111826",
                        borderColor: "#253147",
                        borderRadius: "12px",
                        fontSize: "12px",
                        color: "#F1F5F9",
                      }}
                      formatter={(value: number, name: string) => {
                        if (name === "balance_local") {
                          return [
                            `${fmtLocal(value)} (${formatNaira(
                              value * state.fx_rate
                            )})`,
                            "Runway Cash",
                          ];
                        }
                        return [`${value}%`, "Strain Index"];
                      }}
                    />
                    <Area
                      yAxisId="left"
                      type="monotone"
                      dataKey="balance_local"
                      stroke="#19C370"
                      strokeWidth={2.5}
                      fill="url(#runwayGreenGrad)"
                      dot={{ r: 3, fill: "#19C370", strokeWidth: 0 }}
                      activeDot={{ r: 5, fill: "#19C370" }}
                      isAnimationActive={false}
                    />
                    <Line
                      yAxisId="right"
                      type="monotone"
                      dataKey="stress"
                      stroke="#F59E0B"
                      strokeWidth={2}
                      dot={{ r: 3, fill: "#F59E0B" }}
                      activeDot={{ r: 5, fill: "#F59E0B" }}
                      isAnimationActive={false}
                    />
                  </ComposedChart>
                </ResponsiveContainer>
              </div>
            </div>

            {/* Chronological Black-Box Transaction & Decision Log */}
            <div className="bg-cockpit-bay border border-cockpit-bezel rounded-2xl overflow-hidden shadow-bay">
              <div className="px-5 py-3.5 border-b border-cockpit-bezel flex items-center justify-between">
                <h3 className="font-display text-base font-bold text-white">
                  Black-Box Flight Log
                </h3>
                <span className="font-mono text-xs text-telemetry-muted">
                  {state.history.length} entries
                </span>
              </div>

              <div className="max-h-72 overflow-y-auto divide-y divide-cockpit-bezel/60">
                {[...state.history].reverse().map((snap) => {
                  const positive = snap.net_delta_local >= 0;
                  return (
                    <div
                      key={`${snap.month}-${snap.label}`}
                      className="px-5 py-3 flex items-start justify-between gap-3 hover:bg-cockpit-elevated/40 text-xs"
                    >
                      <div className="flex items-start gap-2.5 min-w-0">
                        <span
                          className={`mt-0.5 px-2 py-0.5 rounded font-mono text-[11px] font-bold shrink-0 border ${
                            positive
                              ? "bg-signal-green-tint text-signal-green-bright border-signal-green-border"
                              : "bg-signal-red-tint text-red-300 border-signal-red-border"
                          }`}
                        >
                          {snap.label}
                        </span>
                        <div className="min-w-0">
                          {snap.events && snap.events.length > 0 ? (
                            <div className="space-y-1.5">
                              {snap.events.map((ev, evIdx) => (
                                <div
                                  key={`${snap.month}-${ev.event_id ?? evIdx}`}
                                  className={
                                    evIdx > 0
                                      ? "pt-1.5 border-t border-cockpit-bezel/50"
                                      : undefined
                                  }
                                >
                                  <p className="font-semibold text-sm text-white truncate">
                                    {ev.event_title}
                                  </p>
                                  <p className="text-telemetry-muted truncate mt-0.5">
                                    {ev.choice_label}
                                    {ev.cost_delta_local !== 0
                                      ? ` (${ev.cost_delta_local > 0 ? "+" : ""}${fmtLocal(
                                          ev.cost_delta_local
                                        )}${
                                          ev.is_refundable_deposit ? " Escrow" : ""
                                        })`
                                      : ev.recurring_expense_delta_local < 0
                                      ? ` (Save ${fmtLocal(
                                          Math.abs(ev.recurring_expense_delta_local)
                                        )}/mo)`
                                      : ev.recurring_expense_delta_local > 0
                                      ? ` (-${fmtLocal(
                                          ev.recurring_expense_delta_local
                                        )}/mo)`
                                      : ""}
                                  </p>
                                </div>
                              ))}
                            </div>
                          ) : (
                            <>
                              <p className="font-semibold text-sm text-white truncate">
                                {snap.event_title}
                              </p>
                              <p className="text-telemetry-muted truncate mt-0.5">
                                {snap.choice_label}
                              </p>
                            </>
                          )}
                        </div>
                      </div>

                      <div className="text-right font-mono tabular-nums shrink-0">
                        <p
                          className={`font-bold text-sm ${
                            positive
                              ? "text-signal-green-bright"
                              : "text-red-400"
                          }`}
                        >
                          {positive ? "+" : ""}
                          {fmtLocal(snap.net_delta_local)}
                        </p>
                        <p className="text-[11px] text-telemetry-muted">
                          Bal: {fmtLocal(snap.balance_local)}
                        </p>
                      </div>
                    </div>
                  );
                })}
              </div>
            </div>
          </div>
        </section>
      </main>
    </div>
  );
}
