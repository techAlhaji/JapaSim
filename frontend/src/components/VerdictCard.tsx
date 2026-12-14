"use client";

import React, { useRef, useState } from "react";
import { toPng } from "html-to-image";
import {
  AlertCircle,
  Award,
  Check,
  CheckCircle2,
  Copy,
  Download,
  Flame,
  Plane,
  RotateCcw,
  Skull,
} from "lucide-react";
import { SimulationState, VerdictResponse } from "@/lib/types";
import { formatCurrency, formatNaira } from "@/lib/api";

interface VerdictCardProps {
  state: SimulationState;
  verdict: VerdictResponse;
  onPlayAgain: () => void;
}

const PATHWAY_NAMES: Record<SimulationState["pathway"], string> = {
  student: "Study Visa",
  job_hunter: "Job Hunter",
  relocating_with_job: "Sponsored Job",
};

export default function VerdictCard({
  state,
  verdict,
  onPlayAgain,
}: VerdictCardProps) {
  const exportFrameRef = useRef<HTMLDivElement>(null);
  const [isDownloading, setIsDownloading] = useState(false);
  const [exportError, setExportError] = useState<string | null>(null);
  const [copiedCaption, setCopiedCaption] = useState(false);

  const isVictory = verdict.status === "survived";
  const isBurnout = verdict.status === "game_over_burnout";
  const bufferMet = verdict.recommended_extra_naira_buffer <= 0;

  const handleDownloadPng = async () => {
    if (!exportFrameRef.current || isDownloading) return;
    setIsDownloading(true);
    setExportError(null);
    try {
      const node = exportFrameRef.current;
      const dataUrl = await toPng(node, {
        cacheBust: true,
        pixelRatio: 2,
        backgroundColor: "#0B0F17",
      });
      const link = document.createElement("a");
      link.download = `JapaSim-${state.city_name}-${verdict.status}.png`;
      link.href = dataUrl;
      link.click();
    } catch (err) {
      console.error("Failed to generate PNG:", err);
      setExportError(
        "Could not render PNG image in this browser. You can still copy the X post summary or take a screenshot."
      );
    } finally {
      setIsDownloading(false);
    }
  };

  const handleCopyShareText = async () => {
    const emoji = isVictory ? "🟢" : "🔴";
    const bufferLine = bufferMet
      ? "Safety Buffer: 3-Month Reserve Target Met ✓"
      : `Extra Naira Buffer Needed: +${formatNaira(
          verdict.recommended_extra_naira_buffer
        )}`;

    const text = `${emoji} ${verdict.headline} — ${state.city_name}, ${
      state.country
    } ${state.flag_emoji}\n\nRoute: LOS ✈ ${
      state.airport_code
    } (${PATHWAY_NAMES[state.pathway]})\nDeparture Naira: ${formatNaira(
      state.starting_naira
    )}\nClosing Balance: ${formatCurrency(
      verdict.final_balance_local,
      state.currency_symbol
    )} (${formatNaira(verdict.final_balance_naira)})\nLargest Drain: ${
      verdict.biggest_money_drain_label
    }\n${bufferLine}\n\nTested my 12-month relocation runway on JapaSim!`;

    try {
      await navigator.clipboard.writeText(text);
      setCopiedCaption(true);
      setTimeout(() => setCopiedCaption(false), 2400);
    } catch {
      // ignore clipboard restriction
    }
  };

  const maxHistBalance = Math.max(
    1,
    ...state.history.map((h) => Math.max(0, h.balance_local))
  );

  return (
    <div className="min-h-screen bg-cockpit text-telemetry-bright py-7 sm:py-10 px-4 sm:px-6">
      <div className="max-w-4xl mx-auto space-y-6">
        {/* Exportable Dark-Framed Ivory Die-Cut Boarding Pass */}
        <div
          ref={exportFrameRef}
          style={{ backgroundColor: "#0B0F17" }}
          className="p-3 sm:p-6 rounded-3xl border border-cockpit-bezel"
        >
          <div className="bg-ticket text-ticket-ink rounded-2xl overflow-hidden shadow-ticket border border-ticket-rule">
            {/* Top Signal Bar */}
            <div
              className={`h-2 w-full ${
                isVictory ? "bg-signal-naija" : "bg-signal-red"
              }`}
            />

            {/* Dark Avionics Boarding Crown */}
            <div className="bg-ticket-ink text-white px-5 sm:px-8 py-5 sm:py-6 flex flex-col sm:flex-row sm:items-center justify-between gap-4">
              <div>
                <div className="flex items-center gap-2 flex-wrap">
                  <span className="font-mono text-[11px] uppercase tracking-widest text-signal-green-bright font-bold">
                    JapaSim · Black-Box Flight Debrief
                  </span>
                  <span className="font-mono text-[11px] px-2 py-0.5 rounded bg-white/10 text-telemetry-secondary">
                    {PATHWAY_NAMES[state.pathway]}
                  </span>
                </div>
                <h2 className="font-display text-xl sm:text-2xl font-bold mt-1.5">
                  {state.flag_emoji} {state.city_name}, {state.country}
                </h2>
                <p className="font-mono text-xs text-telemetry-muted mt-0.5">
                  Departure Capital: {formatNaira(state.starting_naira, false)}{" "}
                  ({formatCurrency(state.starting_local, state.currency_symbol)})
                </p>
              </div>

              {/* Airport Vector Pill */}
              <div className="bg-cockpit border border-cockpit-bezel rounded-xl px-4 py-3 flex items-center justify-between sm:justify-end gap-4 shrink-0">
                <div>
                  <p className="font-display text-2xl font-bold leading-none text-white">
                    LOS
                  </p>
                  <p className="font-mono text-[10px] uppercase text-telemetry-muted mt-1">
                    Lagos, NG
                  </p>
                </div>
                <Plane
                  className={`w-5 h-5 shrink-0 ${
                    isVictory ? "text-signal-green-bright" : "text-signal-red"
                  }`}
                />
                <div className="text-right">
                  <p
                    className={`font-display text-2xl font-bold leading-none ${
                      isVictory ? "text-signal-green-bright" : "text-signal-red"
                    }`}
                  >
                    {state.airport_code}
                  </p>
                  <p className="font-mono text-[10px] uppercase text-telemetry-muted mt-1 truncate max-w-[110px]">
                    {state.city_name}
                  </p>
                </div>
              </div>
            </div>

            {/* Perforated Tear Divider with Dark Cockpit Notches */}
            <div className="relative flex items-center bg-ticket">
              <div
                style={{ backgroundColor: "#0B0F17" }}
                className="w-5 h-5 rounded-full -ml-2.5 border-r border-ticket-rule"
              />
              <div className="flex-1 border-b-2 border-dashed border-ticket-rule mx-2" />
              <div
                style={{ backgroundColor: "#0B0F17" }}
                className="w-5 h-5 rounded-full -mr-2.5 border-l border-ticket-rule"
              />
            </div>

            {/* Debrief Body */}
            <div className="p-5 sm:p-8 space-y-6 bg-ticket">
              {/* Mission Outcome Stamp + 12-Month Runway Profile */}
              <div className="flex flex-col md:flex-row md:items-center justify-between gap-5 pb-6 border-b border-ticket-rule">
                <div>
                  <div
                    className={`inline-flex items-center gap-2 px-3 py-1 rounded-md font-mono text-xs font-bold uppercase tracking-wider border mb-3 ${
                      isVictory
                        ? "bg-emerald-950/10 text-signal-naija border-signal-naija/40"
                        : "bg-red-950/10 text-red-700 border-red-400"
                    }`}
                  >
                    {isVictory ? (
                      <Award className="w-4 h-4" />
                    ) : isBurnout ? (
                      <Flame className="w-4 h-4" />
                    ) : (
                      <Skull className="w-4 h-4" />
                    )}
                    {isVictory
                      ? "TOUCHDOWN · 12 / 12 MONTHS CLEARED"
                      : "MAYDAY · RUNWAY EXHAUSTED"}
                  </div>

                  <h1
                    className={`font-display text-3xl sm:text-4xl font-bold tracking-tight ${
                      isVictory ? "text-signal-naija" : "text-red-700"
                    }`}
                  >
                    {verdict.headline}
                  </h1>
                  <p className="text-sm sm:text-base text-ticket-muted mt-1 font-medium">
                    {verdict.subheadline}
                  </p>
                </div>

                {/* 12-Month Altitude Spark Bars */}
                <div className="bg-ticket-surface border border-ticket-rule rounded-xl px-4 py-3 shrink-0 self-start md:self-auto">
                  <p className="font-mono text-[10px] uppercase tracking-wider text-ticket-muted font-bold mb-2">
                    12-Month Cash Altitude (M0–M12)
                  </p>
                  <div className="flex items-end gap-1.5 h-11">
                    {Array.from({ length: 13 }).map((_, idx) => {
                      const snap = state.history[idx];
                      if (!snap) {
                        return (
                          <div
                            key={idx}
                            className="w-2.5 h-1.5 rounded-xs bg-ticket-well"
                          />
                        );
                      }
                      const pct = Math.max(
                        14,
                        Math.round(
                          (Math.max(0, snap.balance_local) / maxHistBalance) *
                            100
                        )
                      );
                      const positive = snap.balance_local > 0;
                      return (
                        <div
                          key={idx}
                          style={{ height: `${pct}%` }}
                          className={`w-2.5 rounded-xs ${
                            positive ? "bg-signal-naija" : "bg-red-600"
                          }`}
                        />
                      );
                    })}
                  </div>
                </div>
              </div>

              {/* 4 High-Clarity Financial Telemetry Cells */}
              <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3.5">
                {/* 1. Closing Balance */}
                <div className="bg-ticket-surface border border-ticket-rule rounded-xl p-4">
                  <p className="font-mono text-[11px] uppercase tracking-wider text-ticket-muted font-bold">
                    Closing Balance
                  </p>
                  <p
                    className={`font-mono text-2xl font-bold tabular-nums mt-1 ${
                      verdict.final_balance_local > 0
                        ? "text-signal-naija"
                        : "text-red-700"
                    }`}
                  >
                    {formatCurrency(
                      verdict.final_balance_local,
                      state.currency_symbol
                    )}
                  </p>
                  <p className="font-mono text-xs text-ticket-muted mt-0.5 tabular-nums">
                    ≈ {formatNaira(verdict.final_balance_naira)}
                  </p>
                </div>

                {/* 2. Closing Strain */}
                <div className="bg-ticket-surface border border-ticket-rule rounded-xl p-4">
                  <p className="font-mono text-[11px] uppercase tracking-wider text-ticket-muted font-bold">
                    Final Strain / BP
                  </p>
                  <p className="font-mono text-2xl font-bold tabular-nums text-ticket-ink mt-1">
                    {verdict.final_stress}%
                  </p>
                  <p className="font-mono text-xs text-ticket-muted mt-0.5">
                    {verdict.months_completed} of 12 months completed
                  </p>
                </div>

                {/* 3. Biggest Money Drain */}
                <div className="bg-red-50/80 border border-red-200 rounded-xl p-4">
                  <p className="font-mono text-[11px] uppercase tracking-wider text-red-800 font-bold">
                    Largest Cash Drain
                  </p>
                  <p className="font-display text-sm sm:text-base font-bold text-ticket-ink mt-1 truncate">
                    {verdict.biggest_money_drain_label}
                  </p>
                  <p className="font-mono text-xs font-bold text-red-700 mt-0.5 tabular-nums">
                    -
                    {formatCurrency(
                      verdict.biggest_money_drain_local,
                      state.currency_symbol
                    )}{" "}
                    ({formatNaira(verdict.biggest_money_drain_naira)})
                  </p>
                </div>

                {/* 4. Smart Recommended Buffer OR Reserve Target Met */}
                {bufferMet ? (
                  <div className="bg-emerald-50 border border-emerald-300 rounded-xl p-4">
                    <p className="font-mono text-[11px] uppercase tracking-wider text-signal-naija font-bold">
                      Safety Reserve
                    </p>
                    <p className="font-display text-lg font-bold text-signal-naija mt-1 inline-flex items-center gap-1.5">
                      <CheckCircle2 className="w-5 h-5 shrink-0" />
                      Reserve Met
                    </p>
                    <p className="text-xs text-emerald-900/80 mt-0.5">
                      3-month post-Year-1 cushion covered
                    </p>
                  </div>
                ) : (
                  <div className="bg-amber-50 border border-amber-300 rounded-xl p-4">
                    <p className="font-mono text-[11px] uppercase tracking-wider text-amber-900 font-bold">
                      Extra Naira Buffer
                    </p>
                    <p className="font-mono text-2xl font-bold tabular-nums text-amber-900 mt-1">
                      +{formatNaira(verdict.recommended_extra_naira_buffer)}
                    </p>
                    <p className="text-xs text-amber-900/80 mt-0.5">
                      Needed for safe 3-mo reserve
                    </p>
                  </div>
                )}
              </div>

              {/* Brutally Honest AI Post-Mortem */}
              <div className="bg-ticket-surface border-l-4 border-l-signal-naija border border-ticket-rule rounded-xl p-5">
                <p className="font-mono text-[11px] uppercase tracking-wider text-signal-naija font-bold mb-2">
                  Black-Box Assessment (
                  {state.language === "pidgin"
                    ? "🇳🇬 Nigerian Pidgin"
                    : "🇬🇧 Plain English"}
                  )
                </p>
                <p className="text-base sm:text-lg font-medium text-ticket-ink leading-relaxed">
                  &ldquo;{verdict.verdict_text}&rdquo;
                </p>
              </div>

              {/* Boarding Stub Telemetry Footer with Authentic Inline SVG Barcode */}
              <div className="pt-4 border-t border-ticket-rule flex flex-col sm:flex-row sm:items-center justify-between gap-3">
                <div className="font-mono text-[11px] text-ticket-muted space-y-0.5">
                  <p className="font-bold text-ticket-ink">
                    JAPASIM · 12-MONTH RELOCATION RUNWAY SIMULATOR
                  </p>
                  <p>
                    FX: 1 {state.currency_code} = ₦
                    {state.fx_rate.toLocaleString()} · ROUTE: LOS-
                    {state.airport_code}
                  </p>
                </div>

                {/* Decorative Airline Boarding Pass Barcode (Inline SVG — 100% PNG-export safe) */}
                <svg
                  aria-hidden="true"
                  viewBox="0 0 180 28"
                  className="h-7 w-44 text-ticket-ink/85 shrink-0"
                  fill="currentColor"
                >
                  <rect x="0" y="0" width="3" height="28" />
                  <rect x="5" y="0" width="1.5" height="28" />
                  <rect x="9" y="0" width="4" height="28" />
                  <rect x="15" y="0" width="1.5" height="28" />
                  <rect x="19" y="0" width="2.5" height="28" />
                  <rect x="24" y="0" width="5" height="28" />
                  <rect x="31" y="0" width="1.5" height="28" />
                  <rect x="35" y="0" width="3" height="28" />
                  <rect x="41" y="0" width="2" height="28" />
                  <rect x="45" y="0" width="4" height="28" />
                  <rect x="52" y="0" width="1.5" height="28" />
                  <rect x="56" y="0" width="3" height="28" />
                  <rect x="61" y="0" width="1.5" height="28" />
                  <rect x="66" y="0" width="5" height="28" />
                  <rect x="73" y="0" width="2" height="28" />
                  <rect x="78" y="0" width="3" height="28" />
                  <rect x="84" y="0" width="1.5" height="28" />
                  <rect x="88" y="0" width="4" height="28" />
                  <rect x="95" y="0" width="2" height="28" />
                  <rect x="100" y="0" width="1.5" height="28" />
                  <rect x="104" y="0" width="3.5" height="28" />
                  <rect x="110" y="0" width="5" height="28" />
                  <rect x="117" y="0" width="1.5" height="28" />
                  <rect x="121" y="0" width="2.5" height="28" />
                  <rect x="126" y="0" width="4" height="28" />
                  <rect x="133" y="0" width="1.5" height="28" />
                  <rect x="137" y="0" width="3" height="28" />
                  <rect x="143" y="0" width="2" height="28" />
                  <rect x="148" y="0" width="4.5" height="28" />
                  <rect x="155" y="0" width="1.5" height="28" />
                  <rect x="159" y="0" width="3" height="28" />
                  <rect x="165" y="0" width="2" height="28" />
                  <rect x="170" y="0" width="4" height="28" />
                  <rect x="177" y="0" width="3" height="28" />
                </svg>
              </div>
            </div>
          </div>
        </div>

        {exportError && (
          <div
            role="alert"
            className="bg-signal-amber-tint border border-signal-amber-border text-amber-200 rounded-xl px-4 py-3 text-xs sm:text-sm flex items-center gap-2.5"
          >
            <AlertCircle className="w-4 h-4 text-signal-amber shrink-0" />
            <span>{exportError}</span>
          </div>
        )}

        {/* Share & Replay Controls */}
        <div className="flex flex-col sm:flex-row flex-wrap items-stretch sm:items-center justify-center gap-3">
          <button
            type="button"
            onClick={handleDownloadPng}
            disabled={isDownloading}
            className="inline-flex items-center justify-center gap-2.5 px-6 py-3.5 rounded-xl bg-signal-naija hover:bg-signal-green text-white font-display font-bold text-base transition disabled:opacity-60"
          >
            <Download className="w-5 h-5" />
            {isDownloading
              ? "Rendering Boarding Pass PNG..."
              : "Download Boarding Pass for X"}
          </button>

          <button
            type="button"
            onClick={handleCopyShareText}
            className="inline-flex items-center justify-center gap-2 px-5 py-3.5 rounded-xl bg-cockpit-bay hover:bg-cockpit-elevated text-white border border-cockpit-bezel font-semibold text-sm sm:text-base transition"
          >
            {copiedCaption ? (
              <>
                <Check className="w-4 h-4 text-signal-green-bright" />
                Copied X Post!
              </>
            ) : (
              <>
                <Copy className="w-4 h-4 text-telemetry-muted" />
                Copy X Caption
              </>
            )}
          </button>

          <button
            type="button"
            onClick={onPlayAgain}
            className="inline-flex items-center justify-center gap-2 px-5 py-3.5 rounded-xl bg-cockpit-elevated hover:bg-cockpit-hover text-telemetry-bright border border-cockpit-bezel font-semibold text-sm sm:text-base transition"
          >
            <RotateCcw className="w-4 h-4" />
            File Another Flight Plan
          </button>
        </div>

        {/* 3 Pre-Flight Survival Takeaways */}
        <div className="bg-cockpit-bay border border-cockpit-bezel rounded-2xl p-6 sm:p-7 shadow-bay space-y-4">
          <div className="flex items-center justify-between">
            <h3 className="font-display text-lg font-bold text-white">
              Pre-Departure Survival Playbook · {state.city_name}
            </h3>
            <span className="font-mono text-xs text-telemetry-muted hidden sm:inline">
              Illustrative planning takeaways
            </span>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            {verdict.survival_tips.map((tip, idx) => (
              <div
                key={idx}
                className="bg-cockpit border border-cockpit-bezel rounded-xl p-4 text-sm text-telemetry-secondary leading-relaxed"
              >
                <span className="inline-block font-mono text-xs font-bold px-2 py-0.5 rounded bg-signal-green-tint border border-signal-green-border text-signal-green-bright mb-2.5">
                  0{idx + 1}
                </span>
                <p>{tip}</p>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}
