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
  PlaneTakeoff,
  RotateCcw,
  Skull,
} from "lucide-react";
import { LanguageType, SimulationState, VerdictResponse } from "@/lib/types";
import { formatCurrency, formatNaira } from "@/lib/api";
import PreferencesControls from "@/components/PreferencesControls";
import { useAppPreferences } from "@/components/AppPreferencesContext";
import { localizeDrainLabel } from "@/lib/i18n";
import { playSound } from "@/lib/sound";

interface VerdictCardProps {
  state: SimulationState;
  verdict: VerdictResponse;
  onPlayAgain: () => void;
  onLanguageChange?: (lang: LanguageType) => void;
}

export default function VerdictCard({
  state,
  verdict,
  onPlayAgain,
  onLanguageChange,
}: VerdictCardProps) {
  const { language, soundEnabled, t } = useAppPreferences();
  const exportFrameRef = useRef<HTMLDivElement>(null);
  const [isDownloading, setIsDownloading] = useState(false);
  const [exportError, setExportError] = useState<string | null>(null);
  const [copiedCaption, setCopiedCaption] = useState(false);

  const isVictory = verdict.status === "survived";
  const isBurnout = verdict.status === "game_over_burnout";
  const bufferMet = verdict.recommended_extra_naira_buffer <= 0;
  const currencyOpts = {
    currencyCode: state.currency_code,
    destinationId: state.city_id,
  };
  const fmtLocal = (val: number) =>
    formatCurrency(val, state.currency_symbol, false, currencyOpts);

  const pathwayLabel = t.pathways[state.pathway].label;
  const localizedDrainLabel = localizeDrainLabel(
    verdict.biggest_money_drain_label,
    language
  );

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
      setExportError(t.pngExportError);
    } finally {
      setIsDownloading(false);
    }
  };

  const handleCopyShareText = async () => {
    const emoji = isVictory ? "🟢" : "🔴";
    const bufferLine = bufferMet
      ? `${t.recommendedBufferLabelUpper}: ${t.noExtraBufferVal}`
      : `${t.recommendedBufferLabelUpper}: +${formatNaira(
          verdict.recommended_extra_naira_buffer
        )}`;

    const text =
      language === "pidgin"
        ? `${emoji} ${verdict.headline} — ${state.city_name}, ${state.country} ${state.flag_emoji}\n\nRoute: LOS ✈ ${state.airport_code} (${pathwayLabel})\nNaira Start: ${formatNaira(state.starting_naira)}\nClosing Balance: ${fmtLocal(verdict.final_balance_local)} (${formatNaira(verdict.final_balance_naira)})\n${t.topDrainLabelUpper}: ${localizedDrainLabel}\n${bufferLine}\n\nI test my 12-month japa survival runway for JapaSim!`
        : `${emoji} ${verdict.headline} — ${state.city_name}, ${state.country} ${state.flag_emoji}\n\nRoute: LOS ✈ ${state.airport_code} (${pathwayLabel})\nDeparture Naira: ${formatNaira(state.starting_naira)}\nClosing Balance: ${fmtLocal(verdict.final_balance_local)} (${formatNaira(verdict.final_balance_naira)})\n${t.topDrainLabelUpper}: ${localizedDrainLabel}\n${bufferLine}\n\nTested my 12-month relocation runway on JapaSim!`;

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
    <div className="min-h-screen bg-cockpit text-telemetry-bright pb-12">
      {/* Sticky Top Masthead for Post-Flight Controls (Language & Theme always accessible) */}
      <header className="bg-cockpit-bay/95 backdrop-blur-md border-b border-cockpit-bezel sticky top-0 z-30">
        <div className="max-w-5xl mx-auto px-4 sm:px-6 py-3 flex items-center justify-between gap-3">
          <div className="flex items-center gap-2.5 min-w-0">
            <div className="w-8 h-8 rounded-lg bg-signal-naija border border-signal-green-bright/40 flex items-center justify-center text-white shrink-0">
              <PlaneTakeoff className="w-4 h-4" />
            </div>
            <span className="font-mono text-xs uppercase tracking-wider text-telemetry-muted truncate">
              {t.missionSummaryTag}
            </span>
          </div>

          <div className="flex items-center gap-2 shrink-0">
            <PreferencesControls compact onLanguageChange={onLanguageChange} />
            <button
              type="button"
              onClick={onPlayAgain}
              className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-cockpit-elevated hover:bg-cockpit-hover border border-cockpit-bezel text-telemetry-bright font-semibold text-xs sm:text-sm transition shrink-0"
            >
              <RotateCcw className="w-3.5 h-3.5" />
              <span className="hidden sm:inline">{t.reconfigureMission}</span>
            </button>
          </div>
        </div>
      </header>

      <div className="max-w-5xl mx-auto px-4 sm:px-6 pt-5 sm:pt-7 space-y-5">
        {/* Exportable Dark-Framed Ivory Die-Cut Boarding Pass — True 16:9 X-Ready Landscape Aspect */}
        <div
          ref={exportFrameRef}
          style={{ backgroundColor: "#0B0F17", borderColor: "#253147" }}
          className="p-3 sm:p-4 rounded-3xl border"
        >
          <div className="bg-ticket text-ticket-ink rounded-2xl overflow-hidden shadow-ticket border border-ticket-rule">
            {/* Top Signal Bar */}
            <div
              className={`h-1.5 w-full ${
                isVictory ? "bg-signal-naija" : "bg-red-600"
              }`}
            />

            {/* True Horizontal 2-Part Airline Boarding Pass (Main Pass + Vertical Perforated Stub) */}
            <div className="grid grid-cols-1 lg:grid-cols-[1fr_auto_275px]">
              {/* LEFT: MAIN BOARDING PASS */}
              <div className="flex flex-col justify-between">
                {/* Compact Dark Avionics Crown */}
                <div className="bg-ticket-ink text-white px-5 py-3.5 flex flex-wrap items-center justify-between gap-3">
                  <div className="min-w-0">
                    <div className="flex items-center gap-2 flex-wrap">
                      <span
                        style={{ color: "#19C370" }}
                        className="font-mono text-[10px] uppercase tracking-widest font-bold"
                      >
                        {t.routePassHeader}
                      </span>
                      <span
                        style={{ color: "#CBD5E1" }}
                        className="font-mono text-[10px] px-2 py-0.5 rounded bg-white/10"
                      >
                        {pathwayLabel}
                      </span>
                    </div>
                    <h2 className="font-display text-lg sm:text-xl font-bold mt-0.5 text-white truncate">
                      {state.flag_emoji} {state.city_name}, {state.country}
                    </h2>
                  </div>

                  <div className="text-left sm:text-right font-mono text-[11px] shrink-0">
                    <p style={{ color: "#94A3B8" }}>{t.startingCapitalLabel}</p>
                    <p className="font-bold text-white tabular-nums">
                      {formatNaira(state.starting_naira, false)}{" "}
                      <span style={{ color: "#94A3B8" }}>
                        ({fmtLocal(state.starting_local)})
                      </span>
                    </p>
                  </div>
                </div>

                {/* Compact Debrief Body */}
                <div className="p-4 sm:p-5 space-y-3.5 bg-ticket flex-1 flex flex-col justify-between">
                  {/* Outcome Stamp + Headline */}
                  <div className="flex flex-wrap items-center justify-between gap-2">
                    <div className="min-w-0">
                      <div
                        className={`inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded font-mono text-[10px] font-bold uppercase tracking-wider border mb-1.5 ${
                          isVictory
                            ? "bg-emerald-950/10 text-signal-naija border-signal-naija/40"
                            : "bg-red-950/10 text-red-700 border-red-400"
                        }`}
                      >
                        {isVictory ? (
                          <Award className="w-3.5 h-3.5" />
                        ) : isBurnout ? (
                          <Flame className="w-3.5 h-3.5" />
                        ) : (
                          <Skull className="w-3.5 h-3.5" />
                        )}
                        {isVictory
                          ? t.outcomeBadgeSurvived
                          : isBurnout
                          ? t.outcomeBadgeBurnout
                          : t.outcomeBadgeBroke}
                      </div>
                      <h1
                        className={`font-display text-2xl sm:text-3xl font-bold tracking-tight leading-tight ${
                          isVictory ? "text-signal-naija" : "text-red-700"
                        }`}
                      >
                        {verdict.headline}
                      </h1>
                      <p className="text-xs sm:text-sm text-ticket-muted mt-0.5 font-medium">
                        {verdict.subheadline}
                      </p>
                    </div>
                  </div>

                  {/* 4 Compact High-Clarity KPI Cells */}
                  <div className="grid grid-cols-2 sm:grid-cols-4 gap-2.5">
                    {/* 1. Closing Balance */}
                    <div className="bg-ticket-surface border border-ticket-rule rounded-xl p-2.5">
                      <p className="font-mono text-[10px] uppercase tracking-wider text-ticket-muted font-bold truncate">
                        {t.finalBalanceLabelUpper}
                      </p>
                      <p
                        className={`font-mono text-base sm:text-lg font-bold tabular-nums mt-0.5 leading-tight ${
                          verdict.final_balance_local > 0
                            ? "text-signal-naija"
                            : "text-red-700"
                        }`}
                      >
                        {fmtLocal(verdict.final_balance_local)}
                      </p>
                      <p className="font-mono text-[10px] text-ticket-muted mt-0.5 tabular-nums truncate">
                        ≈ {formatNaira(verdict.final_balance_naira)}
                      </p>
                    </div>

                    {/* 2. Closing Stress */}
                    <div className="bg-ticket-surface border border-ticket-rule rounded-xl p-2.5">
                      <p className="font-mono text-[10px] uppercase tracking-wider text-ticket-muted font-bold truncate">
                        {t.finalStressLabelUpper}
                      </p>
                      <p className="font-mono text-base sm:text-lg font-bold tabular-nums text-ticket-ink mt-0.5 leading-tight">
                        {verdict.final_stress}%
                      </p>
                      <p className="font-mono text-[10px] text-ticket-muted mt-0.5 truncate">
                        {t.monthsSurvivedValue(verdict.months_completed)}
                      </p>
                    </div>

                    {/* 3. Biggest Money Drain */}
                    <div className="bg-red-50/80 border border-red-200 rounded-xl p-2.5">
                      <p className="font-mono text-[10px] uppercase tracking-wider text-red-800 font-bold truncate">
                        {t.topDrainLabelUpper}
                      </p>
                      <p className="font-display text-xs sm:text-sm font-bold text-ticket-ink mt-0.5 truncate leading-tight">
                        {localizedDrainLabel}
                      </p>
                      <p className="font-mono text-[10px] font-bold text-red-700 mt-0.5 tabular-nums truncate">
                        -{fmtLocal(verdict.biggest_money_drain_local)}
                      </p>
                    </div>

                    {/* 4. Smart Recommended Buffer */}
                    {bufferMet ? (
                      <div className="bg-emerald-50 border border-emerald-300 rounded-xl p-2.5">
                        <p className="font-mono text-[10px] uppercase tracking-wider text-signal-naija font-bold truncate">
                          {t.recommendedBufferLabelUpper}
                        </p>
                        <p className="font-display text-sm font-bold text-signal-naija mt-0.5 inline-flex items-center gap-1 leading-tight">
                          <CheckCircle2 className="w-3.5 h-3.5 shrink-0" />
                          <span className="truncate">{t.noExtraBufferVal}</span>
                        </p>
                        <p className="text-[10px] text-emerald-900/80 mt-0.5 truncate">
                          {t.reserveTargetMetSub}
                        </p>
                      </div>
                    ) : (
                      <div className="bg-amber-50 border border-amber-300 rounded-xl p-2.5">
                        <p className="font-mono text-[10px] uppercase tracking-wider text-amber-900 font-bold truncate">
                          {t.recommendedBufferLabelUpper}
                        </p>
                        <p className="font-mono text-base sm:text-lg font-bold tabular-nums text-amber-900 mt-0.5 leading-tight truncate">
                          +{formatNaira(verdict.recommended_extra_naira_buffer)}
                        </p>
                        <p className="text-[10px] text-amber-900/80 mt-0.5 truncate">
                          {t.extraReserveSub}
                        </p>
                      </div>
                    )}
                  </div>

                  {/* Compact Post-Mortem Quote */}
                  <div className="bg-ticket-surface border-l-4 border-l-signal-naija border border-ticket-rule rounded-xl px-3.5 py-2.5">
                    <p className="font-mono text-[10px] uppercase tracking-wider text-signal-naija font-bold mb-1">
                      {t.aiAssessmentTitle} (
                      {language === "pidgin"
                        ? `🇳🇬 ${t.langPidgin}`
                        : `🇬🇧 ${t.langEnglish}`}
                      )
                    </p>
                    <p className="text-xs sm:text-sm font-medium text-ticket-ink leading-snug line-clamp-3">
                      &ldquo;{verdict.verdict_text}&rdquo;
                    </p>
                  </div>

                  {/* Compact Watermark Line */}
                  <div className="flex flex-wrap items-center justify-between gap-2 font-mono text-[10px] text-ticket-muted pt-1 border-t border-ticket-rule/70">
                    <span className="font-bold text-ticket-ink">
                      {t.verdictCardFooterRoute(state.city_name, state.country)}
                    </span>
                    <span>
                      FX: 1 {state.currency_code} = ₦
                      {state.fx_rate.toLocaleString()} · {t.verdictCardFooterWatermark}
                    </span>
                  </div>
                </div>
              </div>

              {/* VERTICAL PERFORATED TEAR DIVIDER (Desktop) / HORIZONTAL (Mobile) */}
              <div className="relative flex lg:flex-col items-center justify-between bg-ticket">
                <div
                  style={{ backgroundColor: "#0B0F17" }}
                  className="w-4 h-4 rounded-full -ml-2 lg:ml-0 lg:-mt-2 border-r lg:border-r-0 lg:border-b border-ticket-rule shrink-0"
                />
                <div className="flex-1 border-b-2 lg:border-b-0 lg:border-r-2 border-dashed border-ticket-rule mx-1.5 lg:mx-0 lg:my-1.5" />
                <div
                  style={{ backgroundColor: "#0B0F17" }}
                  className="w-4 h-4 rounded-full -mr-2 lg:mr-0 lg:-mb-2 border-l lg:border-l-0 lg:border-t border-ticket-rule shrink-0"
                />
              </div>

              {/* RIGHT: DETACHABLE BOARDING STUB */}
              <div className="bg-ticket-surface flex flex-col justify-between p-4 sm:p-5 gap-4">
                {/* Airport Vector Header */}
                <div
                  style={{ backgroundColor: "#0B0F17", borderColor: "#253147" }}
                  className="border rounded-xl px-3.5 py-3 text-white"
                >
                  <div className="flex items-center justify-between gap-2">
                    <div>
                      <p className="font-display text-2xl font-bold leading-none text-white">
                        LOS
                      </p>
                      <p
                        style={{ color: "#94A3B8" }}
                        className="font-mono text-[9px] uppercase mt-1"
                      >
                        Lagos, NG
                      </p>
                    </div>
                    <Plane
                      style={{ color: isVictory ? "#19C370" : "#EF4444" }}
                      className="w-5 h-5 shrink-0"
                    />
                    <div className="text-right">
                      <p
                        style={{ color: isVictory ? "#19C370" : "#EF4444" }}
                        className="font-display text-2xl font-bold leading-none"
                      >
                        {state.airport_code}
                      </p>
                      <p
                        style={{ color: "#94A3B8" }}
                        className="font-mono text-[9px] uppercase mt-1 truncate max-w-[92px]"
                      >
                        {state.city_name}
                      </p>
                    </div>
                  </div>
                </div>

                {/* 12-Month Runway Sparkline */}
                <div className="bg-ticket border border-ticket-rule rounded-xl px-3.5 py-3">
                  <p className="font-mono text-[10px] uppercase tracking-wider text-ticket-muted font-bold mb-2">
                    {t.altitudeProfileTitle}
                  </p>
                  <div className="flex items-end justify-between gap-1 h-14">
                    {Array.from({ length: 13 }).map((_, idx) => {
                      const snap = state.history[idx];
                      if (!snap) {
                        return (
                          <div
                            key={idx}
                            className="flex-1 h-1.5 rounded-xs bg-ticket-well"
                          />
                        );
                      }
                      const pct = Math.max(
                        16,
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
                          className={`flex-1 rounded-xs ${
                            positive ? "bg-signal-naija" : "bg-red-600"
                          }`}
                        />
                      );
                    })}
                  </div>
                  <div className="flex items-center justify-between font-mono text-[9px] text-ticket-muted mt-1.5">
                    <span>M0</span>
                    <span>M6</span>
                    <span>M12</span>
                  </div>
                </div>

                {(state.refundable_deposits_local ?? 0) > 0 && (
                  <p className="text-[10px] font-mono text-ticket-muted bg-ticket border border-ticket-rule rounded-lg px-2.5 py-1.5 leading-snug">
                    {t.escrowProtectedNote(
                      fmtLocal(state.refundable_deposits_local ?? 0)
                    )}
                  </p>
                )}

                {/* Authentic Inline SVG Barcode */}
                <div className="pt-2 border-t border-ticket-rule flex flex-col items-center gap-1">
                  <svg
                    aria-hidden="true"
                    viewBox="0 0 180 30"
                    className="h-7 w-full text-ticket-ink/85"
                    fill="currentColor"
                    preserveAspectRatio="none"
                  >
                    <rect x="0" y="0" width="3" height="30" />
                    <rect x="5" y="0" width="1.5" height="30" />
                    <rect x="9" y="0" width="4" height="30" />
                    <rect x="15" y="0" width="1.5" height="30" />
                    <rect x="19" y="0" width="2.5" height="30" />
                    <rect x="24" y="0" width="5" height="30" />
                    <rect x="31" y="0" width="1.5" height="30" />
                    <rect x="35" y="0" width="3" height="30" />
                    <rect x="41" y="0" width="2" height="30" />
                    <rect x="45" y="0" width="4" height="30" />
                    <rect x="52" y="0" width="1.5" height="30" />
                    <rect x="56" y="0" width="3" height="30" />
                    <rect x="61" y="0" width="1.5" height="30" />
                    <rect x="66" y="0" width="5" height="30" />
                    <rect x="73" y="0" width="2" height="30" />
                    <rect x="78" y="0" width="3" height="30" />
                    <rect x="84" y="0" width="1.5" height="30" />
                    <rect x="88" y="0" width="4" height="30" />
                    <rect x="95" y="0" width="2" height="30" />
                    <rect x="100" y="0" width="1.5" height="30" />
                    <rect x="104" y="0" width="3.5" height="30" />
                    <rect x="110" y="0" width="5" height="30" />
                    <rect x="117" y="0" width="1.5" height="30" />
                    <rect x="121" y="0" width="2.5" height="30" />
                    <rect x="126" y="0" width="4" height="30" />
                    <rect x="133" y="0" width="1.5" height="30" />
                    <rect x="137" y="0" width="3" height="30" />
                    <rect x="143" y="0" width="2" height="30" />
                    <rect x="148" y="0" width="4.5" height="30" />
                    <rect x="155" y="0" width="1.5" height="30" />
                    <rect x="159" y="0" width="3" height="30" />
                    <rect x="165" y="0" width="2" height="30" />
                    <rect x="170" y="0" width="4" height="30" />
                    <rect x="177" y="0" width="3" height="30" />
                  </svg>
                  <p className="font-mono text-[9px] uppercase tracking-[0.2em] text-ticket-muted">
                    JAPASIM · LOS-{state.airport_code} · M{verdict.months_completed}
                  </p>
                </div>
              </div>
            </div>
          </div>
        </div>

        {exportError && (
          <div
            role="alert"
            className="bg-signal-amber-tint border border-signal-amber-border text-signal-amber-text rounded-xl px-4 py-3 text-xs sm:text-sm flex items-center gap-2.5"
          >
            <AlertCircle className="w-4 h-4 text-signal-amber shrink-0" />
            <span>{exportError}</span>
          </div>
        )}

        {/* Share & Replay Controls */}
        <div className="flex flex-col sm:flex-row flex-wrap items-stretch sm:items-center justify-center gap-3">
          <button
            type="button"
            onClick={() => {
              playSound("click", soundEnabled);
              void handleDownloadPng();
            }}
            disabled={isDownloading}
            className="inline-flex items-center justify-center gap-2.5 px-6 py-3.5 rounded-xl bg-signal-naija hover:bg-signal-green hover:-translate-y-0.5 active:scale-[0.985] text-white font-display font-bold text-base transition-all duration-150 disabled:opacity-60"
          >
            <Download className="w-5 h-5" />
            {isDownloading ? t.renderingPngButton : t.downloadPngButton}
          </button>

          <button
            type="button"
            onClick={() => {
              playSound("click", soundEnabled);
              void handleCopyShareText();
            }}
            className="inline-flex items-center justify-center gap-2 px-5 py-3.5 rounded-xl bg-cockpit-bay hover:bg-cockpit-elevated hover:-translate-y-0.5 active:scale-[0.985] text-telemetry-bright border border-cockpit-bezel font-semibold text-sm sm:text-base transition-all duration-150"
          >
            {copiedCaption ? (
              <>
                <Check className="w-4 h-4 text-signal-green-bright" />
                {language === "pidgin" ? "Don Copy!" : "Copied!"}
              </>
            ) : (
              <>
                <Copy className="w-4 h-4 text-telemetry-muted" />
                {t.shareOnXButton}
              </>
            )}
          </button>

          <button
            type="button"
            onClick={onPlayAgain}
            className="inline-flex items-center justify-center gap-2 px-5 py-3.5 rounded-xl bg-cockpit-elevated hover:bg-cockpit-hover text-telemetry-bright border border-cockpit-bezel font-semibold text-sm sm:text-base transition"
          >
            <RotateCcw className="w-4 h-4" />
            {t.runAnotherFlightButton}
          </button>
        </div>

        {/* 3 Pre-Flight Survival Takeaways */}
        <div className="bg-cockpit-bay border border-cockpit-bezel rounded-2xl p-6 sm:p-7 shadow-bay space-y-4">
          <div className="flex items-center justify-between">
            <h3 className="font-display text-lg font-bold text-telemetry-bright">
              {t.survivalPlaybookTitle} · {state.city_name}
            </h3>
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
