"use client";

import React, { useEffect, useMemo, useRef, useState } from "react";
import { motion, AnimatePresence } from "framer-motion";
import {
  Plane,
  CheckCircle2,
  Radio,
  Compass,
  Gauge,
  Navigation,
  FastForward,
  Sparkles,
} from "lucide-react";
import type { LanguageType, PathwayType } from "@/lib/types";
import {
  playSound,
  startFlightAmbience,
  stopFlightAmbience,
  updateFlightAmbience,
} from "@/lib/sound";

export interface TakeoffFlightInfo {
  cityId: string;
  cityName: string;
  country: string;
  airportCode: string;
  flagEmoji: string;
  currencyCode: string;
  pathway: PathwayType;
  startingNaira: number;
}

interface FlightTakeoffOverlayProps {
  flight: TakeoffFlightInfo | null;
  language: LanguageType;
  soundEnabled: boolean;
  isReadyToLand: boolean;
  onComplete: () => void;
}

const FLIGHT_DURATION_MS = 35_000;

const DISTANCE_KM_BY_CITY: Record<string, number> = {
  manchester: 5250,
  toronto: 8950,
  berlin: 4880,
  houston: 10180,
  dubai: 5930,
  dublin: 5190,
  sydney: 15430,
  kigali: 3120,
  amsterdam: 5120,
  paris: 4720,
  helsinki: 6180,
  doha: 5620,
  johannesburg: 4520,
  nairobi: 3820,
  singapore: 11260,
  auckland: 17120,
};

// Quadratic Bezier geometry for LOS (56, 128) -> Control (280, -16) -> Dest (504, 128)
const P0 = { x: 56, y: 128 };
const P1 = { x: 280, y: -16 };
const P2 = { x: 504, y: 128 };
const ARC_PATH_D = `M ${P0.x} ${P0.y} Q ${P1.x} ${P1.y} ${P2.x} ${P2.y}`;
const APPROX_ARC_LENGTH = 510;

function evalArcPoint(t: number) {
  const clamped = Math.max(0, Math.min(1, t));
  const u = 1 - clamped;
  const x = u * u * P0.x + 2 * u * clamped * P1.x + clamped * clamped * P2.x;
  const y = u * u * P0.y + 2 * u * clamped * P1.y + clamped * clamped * P2.y;
  const dx = 2 * u * (P1.x - P0.x) + 2 * clamped * (P2.x - P1.x);
  const dy = 2 * u * (P1.y - P0.y) + 2 * clamped * (P2.y - P1.y);
  // lucide Plane points toward +45deg (top-right); align nose with curve tangent
  const angleDeg = (Math.atan2(dy, dx) * 180) / Math.PI + 45;
  return { x, y, angleDeg };
}

function formatNairaShort(amount: number): string {
  if (amount >= 1_000_000) {
    return `₦${(amount / 1_000_000).toFixed(1)}M`;
  }
  return `₦${Math.round(amount).toLocaleString("en-NG")}`;
}

export default function FlightTakeoffOverlay({
  flight,
  language,
  soundEnabled,
  isReadyToLand,
  onComplete,
}: FlightTakeoffOverlayProps) {
  const [progress, setProgress] = useState(0);
  const completedRef = useRef(false);
  const lastPhaseRef = useRef(-1);
  const onCompleteRef = useRef(onComplete);
  onCompleteRef.current = onComplete;

  // Reset state whenever a new flight launches
  useEffect(() => {
    if (!flight) {
      setProgress(0);
      completedRef.current = false;
      lastPhaseRef.current = -1;
      return;
    }

    completedRef.current = false;
    lastPhaseRef.current = 0;
    startFlightAmbience(soundEnabled);
    const startTime = performance.now();

    const interval = window.setInterval(() => {
      const elapsed = performance.now() - startTime;
      const next = Math.min(1, elapsed / FLIGHT_DURATION_MS);
      setProgress(next);
    }, 80);

    return () => {
      window.clearInterval(interval);
      stopFlightAmbience();
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [flight]);

  // Continuously modulate flying airplane engine sound with flight progress & mute toggle
  useEffect(() => {
    if (!flight) {
      stopFlightAmbience();
      return;
    }
    updateFlightAmbience(progress, soundEnabled);
  }, [flight, progress, soundEnabled]);

  // Determine flight phase index (0..4)
  const phaseIdx = useMemo(() => {
    if (progress < 0.16) return 0; // Gate Departure & FX Settlement
    if (progress < 0.36) return 1; // Takeoff & Climb
    if (progress < 0.76) return 2; // Cruising Altitude
    if (progress < 0.96) return 3; // Final Approach
    return 4; // Touchdown
  }, [progress]);

  // Trigger subtle audio cues on major flight phase milestones
  useEffect(() => {
    if (!flight) return;
    if (phaseIdx > lastPhaseRef.current) {
      lastPhaseRef.current = phaseIdx;
      if (phaseIdx === 2 || phaseIdx === 3) {
        playSound("radarPing", soundEnabled);
      } else if (phaseIdx === 4) {
        playSound("touchdown", soundEnabled);
      }
    }
  }, [flight, phaseIdx, soundEnabled]);

  // Auto-complete once the full flight finishes AND backend is ready
  useEffect(() => {
    if (!flight || completedRef.current) return;
    if (progress >= 1 && isReadyToLand) {
      completedRef.current = true;
      const t = window.setTimeout(() => {
        onCompleteRef.current();
      }, 450);
      return () => window.clearTimeout(t);
    }
  }, [flight, progress, isReadyToLand]);

  const handleSkip = () => {
    if (!isReadyToLand || completedRef.current) return;
    completedRef.current = true;
    stopFlightAmbience();
    playSound("touchdown", soundEnabled);
    onCompleteRef.current();
  };

  if (!flight) return null;

  const isPidgin = language === "pidgin";
  const totalDistanceKm =
    DISTANCE_KM_BY_CITY[flight.cityId.toLowerCase()] ?? 6400;

  // Smooth ease-in-out curve for the plane's flight progress
  const easedProgress =
    progress < 0.5
      ? 2 * progress * progress
      : 1 - Math.pow(-2 * progress + 2, 2) / 2;

  const { x: planeX, y: planeY, angleDeg: planeAngle } =
    evalArcPoint(easedProgress);
  const planeLeftPct = (planeX / 560) * 100;
  const planeTopPct = (planeY / 160) * 100;

  // Live telemetry calculations
  const altitudeFt =
    progress < 0.12
      ? 0
      : progress < 0.38
      ? Math.round(((progress - 0.12) / 0.26) * 38000)
      : progress < 0.78
      ? 38000 + Math.round(Math.sin(progress * 28) * 120)
      : Math.max(0, Math.round(((0.98 - progress) / 0.2) * 38000));

  const airspeedKts =
    progress < 0.08
      ? Math.round((progress / 0.08) * 35)
      : progress < 0.32
      ? Math.round(35 + ((progress - 0.08) / 0.24) * 455)
      : progress < 0.78
      ? 490 + Math.round(Math.cos(progress * 22) * 6)
      : Math.max(135, Math.round(490 - ((progress - 0.78) / 0.22) * 355));

  const remainingKm = Math.max(
    0,
    Math.round(totalDistanceKm * (1 - easedProgress))
  );
  const etaSeconds = Math.max(
    0,
    Math.ceil(((1 - progress) * FLIGHT_DURATION_MS) / 1000)
  );

  const phaseLabels = isPidgin
    ? [
        "GATE DEPARTURE • MMIA LAGOS",
        "RUNWAY LIFTOFF & CLIMB",
        "CRUISING ALTITUDE • 38,000 FT",
        `FINAL APPROACH • ${flight.airportCode}`,
        `TOUCHDOWN • WELCOME TO ${flight.cityName.toUpperCase()}`,
      ]
    : [
        "GATE DEPARTURE • MMIA LAGOS",
        "RUNWAY LIFTOFF & CLIMB",
        "CRUISING ALTITUDE • 38,000 FT",
        `FINAL APPROACH • ${flight.airportCode}`,
        `TOUCHDOWN • WELCOME TO ${flight.cityName.toUpperCase()}`,
      ];

  const statusLines = isPidgin
    ? [
        `Cabin crew don lock door for Murtala Muhammed Int'l (LOS). We dey convert ${formatNairaShort(flight.startingNaira)} enter ${flight.currencyCode}...`,
        `Engine don roar! Plane don lift off Lagos runway heading straight to ${flight.cityName} (${flight.airportCode})...`,
        `We dey cruise smooth at 38,000 ft. Day-1 flight ticket, rent deposit & landing setup don settle for ${flight.currencyCode}...`,
        `Seatbelt on! We dey descend enter ${flight.cityName} (${flight.airportCode}) - border & immigration clearance ready...`,
        `Touchdown! Welcome to ${flight.cityName}, ${flight.country}. Month 01 cockpit don ready!`,
      ]
    : [
        `Cabin doors armed at Murtala Muhammed Int'l (LOS). Converting ${formatNairaShort(flight.startingNaira)} into ${flight.currencyCode}...`,
        `Full thrust on Runway 18R! Climbing out of Lagos toward ${flight.cityName} (${flight.airportCode})...`,
        `Cruising smoothly at 38,000 ft. Upfront flight, housing deposit & Day-1 settlement locked in ${flight.currencyCode}...`,
        `Fasten seatbelts - descending into ${flight.cityName} (${flight.airportCode}). Preparing immigration & Month 01 ledger...`,
        `Touchdown confirmed in ${flight.cityName}, ${flight.country}. Handing over to Month 01 cockpit!`,
      ];

  const pathwayBadge =
    flight.pathway === "student"
      ? isPidgin
        ? "Student Visa"
        : "Student Pathway"
      : flight.pathway === "job_hunter"
      ? isPidgin
        ? "Job Hunter"
        : "Job Hunter Pathway"
      : isPidgin
      ? "Sponsored Job"
      : "Relocating with Job";

  // Rotating in-flight briefing dispatches tailored to pathway & language
  const briefingCards =
    flight.pathway === "student"
      ? isPidgin
        ? [
            `Student Intel: Your visa get strict term-time work hour cap for ${flight.country} - guard your tuition instalment & rent first.`,
            `FX Reality: Every Naira wey you change enter ${flight.currencyCode} matter - watch upfront deposits and monthly bills closely.`,
            `Survival Tip: Stress fit kill run just like zero balance. Balance study deadlines, part-time shifts, and rest.`,
          ]
        : [
            `Student Briefing: Term-time work-hour caps in ${flight.country} are strictly enforced - prioritize tuition deadlines and core rent.`,
            `FX Telemetry: Your Naira capital converts into ${flight.currencyCode} upfront - protect your runway from early settlement shocks.`,
            `Wellbeing Watch: Reaching 100% stress ends the flight just like ₦0 balance. Pace academics, shifts, and recovery.`,
          ]
      : flight.pathway === "job_hunter"
      ? isPidgin
        ? [
            `Job Hunter Intel: First local role for ${flight.cityName} fit take time - protect your ${flight.currencyCode} buffer from Day 1.`,
            `Local Reality: Many employers go check local references, tax ID, and work permit status before permanent offer land.`,
            `Survival Tip: Side hustle cash fit extend your runway, but watch burnout and visa compliance every month.`,
          ]
        : [
            `Job Hunter Briefing: Landing your first full role in ${flight.cityName} takes runway - guard your ${flight.currencyCode} reserve from Day 1.`,
            `Market Reality: Expect credential checks, local reference hurdles, and tax onboarding before steady income stabilizes.`,
            `Wellbeing Watch: Every decision trades cash against stress. Keep both your bank balance and mental energy above redline.`,
          ]
      : isPidgin
      ? [
          `Sponsored Worker Intel: First salary fit delay or enter emergency tax band - keep Day-1 ${flight.currencyCode} buffer intact.`,
          `Probation Focus: Your first 3–6 months for ${flight.cityName} na probation window - protect work permit standing and deliverables.`,
          `Survival Tip: Even with solid salary, rent deposits, utility bills, and home remittances fit squeeze cashflow fast.`,
        ]
      : [
          `Sponsored Job Briefing: First payslips often face tax-code delays or upfront deductions - keep a Day-1 ${flight.currencyCode} cushion.`,
          `Probation Focus: Months 1–6 in ${flight.cityName} set your long-term visa security - balance high performance with sustainable rest.`,
          `Cashflow Watch: High salaries still face steep rent deposits, statutory deductions, and Naira remittance pressure.`,
        ];

  const dispatchIdx = Math.min(
    briefingCards.length - 1,
    Math.floor(progress * briefingCards.length)
  );

  const checklist = isPidgin
    ? [
        { label: `FX Conversion (₦ → ${flight.currencyCode})`, threshold: 0.14 },
        { label: "Day-1 Flight & Housing Deposit", threshold: 0.34 },
        { label: `${flight.cityName} Country Scenarios Loaded`, threshold: 0.62 },
        { label: "Immigration & Month 01 Clearance", threshold: 0.88 },
      ]
    : [
        { label: `FX Conversion (₦ → ${flight.currencyCode})`, threshold: 0.14 },
        { label: "Day-1 Flight & Housing Deposit", threshold: 0.34 },
        { label: `${flight.cityName} Country Scenarios Loaded`, threshold: 0.62 },
        { label: "Immigration & Month 01 Clearance", threshold: 0.88 },
      ];

  return (
    <AnimatePresence>
      <motion.div
        key="flight-takeoff-overlay"
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        exit={{ opacity: 0 }}
        transition={{ duration: 0.35 }}
        role="status"
        aria-live="polite"
        className="fixed inset-0 z-50 bg-[#050911]/96 backdrop-blur-lg flex flex-col items-center justify-center px-4 py-6 overflow-y-auto"
      >
        <motion.div
          initial={{ scale: 0.94, opacity: 0, y: 16 }}
          animate={{ scale: 1, opacity: 1, y: 0 }}
          exit={{ scale: 0.96, opacity: 0 }}
          transition={{ duration: 0.4, ease: [0.22, 1, 0.36, 1] }}
          className="w-full max-w-2xl bg-[#0D1422] border border-[#24324A] rounded-3xl p-5 sm:p-8 shadow-[0_24px_80px_rgba(0,0,0,0.75)] space-y-5 relative overflow-hidden"
        >
          {/* Ambient Radar Grid & Horizon Glow */}
          <div
            aria-hidden="true"
            className="absolute inset-0 opacity-20 pointer-events-none"
            style={{
              backgroundImage:
                "radial-gradient(rgba(25, 195, 112, 0.38) 1px, transparent 1px)",
              backgroundSize: "22px 22px",
            }}
          />
          <div
            aria-hidden="true"
            className="absolute -top-24 left-1/2 -translate-x-1/2 w-[420px] h-[220px] rounded-full bg-[#008751]/15 blur-3xl pointer-events-none"
          />

          {/* Top Avionics Header */}
          <div className="relative flex flex-wrap items-center justify-between gap-2 font-mono text-[11px] uppercase tracking-widest">
            <span className="inline-flex items-center gap-2 text-[#19C370] font-bold">
              <span className="w-2 h-2 rounded-full bg-[#19C370] animate-ping" />
              {phaseLabels[phaseIdx]}
            </span>
            <div className="flex items-center gap-2">
              <span className="px-2.5 py-0.5 rounded-full bg-[#152033] border border-[#263650] text-slate-300">
                {pathwayBadge}
              </span>
              <span className="px-2.5 py-0.5 rounded-full bg-[#008751]/20 border border-[#19C370]/40 text-[#19C370] font-bold">
                {etaSeconds > 0 ? `ETA ${etaSeconds}s` : "LANDED"}
              </span>
            </div>
          </div>

          {/* Flight Corridor Radar Map: LOS -> Destination */}
          <div className="relative rounded-2xl bg-[#080D17]/90 border border-[#1E2B40] px-4 pt-4 pb-3 overflow-hidden">
            {/* Subtle Radar Concentric Rings around Destination */}
            <div className="relative">
              <svg
                viewBox="0 0 560 160"
                className="w-full h-36 sm:h-44 overflow-visible"
                aria-hidden="true"
              >
                <defs>
                  <linearGradient id="flightArcGrad" x1="0%" y1="0%" x2="100%" y2="0%">
                    <stop offset="0%" stopColor="#008751" />
                    <stop offset="55%" stopColor="#19C370" />
                    <stop offset="100%" stopColor="#F59E0B" />
                  </linearGradient>
                  <filter id="arcGlow" x="-10%" y="-20%" width="120%" height="140%">
                    <feGaussianBlur stdDeviation="3.5" result="blur" />
                    <feMerge>
                      <feMergeNode in="blur" />
                      <feMergeNode in="SourceGraphic" />
                    </feMerge>
                  </filter>
                </defs>

                {/* Faint horizon latitude lines */}
                <line x1="20" y1="45" x2="540" y2="45" stroke="#182235" strokeWidth="1" strokeDasharray="3 6" />
                <line x1="20" y1="90" x2="540" y2="90" stroke="#182235" strokeWidth="1" strokeDasharray="3 6" />
                <line x1="20" y1="128" x2="540" y2="128" stroke="#1E2C42" strokeWidth="1" />

                {/* Origin radar rings (LOS) */}
                <circle cx={P0.x} cy={P0.y} r="18" fill="none" stroke="#19C370" strokeOpacity="0.18" strokeWidth="1" />
                <circle cx={P0.x} cy={P0.y} r="32" fill="none" stroke="#19C370" strokeOpacity="0.09" strokeWidth="1" />

                {/* Destination radar rings */}
                <circle
                  cx={P2.x}
                  cy={P2.y}
                  r="18"
                  fill="none"
                  stroke="#F59E0B"
                  strokeOpacity={progress > 0.7 ? "0.45" : "0.18"}
                  strokeWidth="1.2"
                />
                <circle
                  cx={P2.x}
                  cy={P2.y}
                  r="34"
                  fill="none"
                  stroke="#F59E0B"
                  strokeOpacity={progress > 0.7 ? "0.25" : "0.08"}
                  strokeWidth="1"
                />

                {/* Dashed reference flight corridor */}
                <path
                  d={ARC_PATH_D}
                  fill="none"
                  stroke="#25344E"
                  strokeWidth="2.5"
                  strokeDasharray="6 6"
                />

                {/* Live glowing emerald-to-amber contrail */}
                <path
                  d={ARC_PATH_D}
                  fill="none"
                  stroke="url(#flightArcGrad)"
                  strokeWidth="3.8"
                  strokeLinecap="round"
                  filter="url(#arcGlow)"
                  strokeDasharray={APPROX_ARC_LENGTH}
                  strokeDashoffset={Math.max(0, APPROX_ARC_LENGTH * (1 - easedProgress))}
                />

                {/* Origin airport beacon (LOS) */}
                <circle cx={P0.x} cy={P0.y} r="6.5" fill="#008751" stroke="#19C370" strokeWidth="2.5" />

                {/* Destination airport beacon */}
                <circle
                  cx={P2.x}
                  cy={P2.y}
                  r={progress > 0.9 ? 8 : 6.5}
                  fill="#F59E0B"
                  stroke="#FDE68A"
                  strokeWidth="2.5"
                />
              </svg>

              {/* Precision-tracked Aircraft Icon along the Bezier curve */}
              <div
                aria-hidden="true"
                className="absolute inset-0 pointer-events-none"
              >
                <div
                  style={{
                    left: `${planeLeftPct}%`,
                    top: `${planeTopPct}%`,
                    transform: `translate(-50%, -50%) rotate(${planeAngle}deg)`,
                  }}
                  className="absolute transition-[left,top] duration-100 ease-linear"
                >
                  {/* Pulsing radar halo */}
                  <span className="absolute -inset-2 rounded-full bg-[#19C370]/25 animate-ping" />
                  <div className="relative w-10 h-10 sm:w-11 sm:h-11 rounded-full bg-[#008751] border-2 border-[#19C370] shadow-[0_0_28px_rgba(25,195,112,0.85)] flex items-center justify-center text-white">
                    <Plane className="w-5 h-5" />
                  </div>
                </div>
              </div>
            </div>

            {/* Origin & Destination Labels */}
            <div className="flex items-end justify-between gap-4 mt-1 pt-2 border-t border-[#182336]">
              <div>
                <p className="font-mono text-[10px] uppercase tracking-widest text-slate-400">
                  {isPidgin ? "Departure Hub" : "Origin"}
                </p>
                <p className="font-display text-2xl sm:text-3xl font-bold text-white leading-tight">
                  LOS
                </p>
                <p className="font-mono text-xs text-slate-300">
                  🇳🇬 Lagos, Nigeria
                </p>
              </div>

              <div className="text-center hidden sm:block">
                <p className="font-mono text-[10px] uppercase tracking-widest text-[#19C370]">
                  {Math.round(progress * 100)}% {isPidgin ? "Don Go" : "Complete"}
                </p>
                <p className="font-mono text-xs text-slate-400 mt-0.5">
                  {remainingKm.toLocaleString("en-US")} km {isPidgin ? "remain" : "to go"}
                </p>
              </div>

              <div className="text-right">
                <p className="font-mono text-[10px] uppercase tracking-widest text-amber-400">
                  {isPidgin ? "Landing Hub" : "Destination"}
                </p>
                <p className="font-display text-2xl sm:text-3xl font-bold text-[#19C370] leading-tight">
                  {flight.airportCode}
                </p>
                <p className="font-mono text-xs text-slate-200">
                  {flight.flagEmoji} {flight.cityName}, {flight.country}
                </p>
              </div>
            </div>
          </div>

          {/* Live Avionics Telemetry Strip */}
          <div className="relative grid grid-cols-3 gap-2.5">
            <div className="rounded-xl bg-[#111A2B] border border-[#223049] px-3 py-2.5">
              <p className="font-mono text-[10px] uppercase tracking-wider text-slate-400 flex items-center gap-1.5">
                <Compass className="w-3 h-3 text-[#19C370]" />
                {isPidgin ? "Height" : "Altitude"}
              </p>
              <p className="font-mono text-sm sm:text-base font-bold text-white tabular-nums mt-0.5">
                {altitudeFt.toLocaleString("en-US")} <span className="text-[11px] text-slate-400">ft</span>
              </p>
            </div>

            <div className="rounded-xl bg-[#111A2B] border border-[#223049] px-3 py-2.5">
              <p className="font-mono text-[10px] uppercase tracking-wider text-slate-400 flex items-center gap-1.5">
                <Gauge className="w-3 h-3 text-amber-400" />
                {isPidgin ? "Speed" : "Airspeed"}
              </p>
              <p className="font-mono text-sm sm:text-base font-bold text-white tabular-nums mt-0.5">
                {airspeedKts} <span className="text-[11px] text-slate-400">kts</span>
              </p>
            </div>

            <div className="rounded-xl bg-[#111A2B] border border-[#223049] px-3 py-2.5">
              <p className="font-mono text-[10px] uppercase tracking-wider text-slate-400 flex items-center gap-1.5">
                <Navigation className="w-3 h-3 text-sky-400" />
                {isPidgin ? "Dist Left" : "Distance"}
              </p>
              <p className="font-mono text-sm sm:text-base font-bold text-white tabular-nums mt-0.5">
                {remainingKm.toLocaleString("en-US")} <span className="text-[11px] text-slate-400">km</span>
              </p>
            </div>
          </div>

          {/* 4-Step Settlement & Clearance Checklist */}
          <div className="relative grid grid-cols-1 sm:grid-cols-2 gap-2">
            {checklist.map((item) => {
              const done = progress >= item.threshold;
              return (
                <div
                  key={item.label}
                  className={`flex items-center gap-2 rounded-xl px-3 py-2 border text-xs font-mono transition-colors duration-300 ${
                    done
                      ? "bg-[#008751]/15 border-[#19C370]/40 text-emerald-200"
                      : "bg-[#0A101C] border-[#1D2A40] text-slate-400"
                  }`}
                >
                  <CheckCircle2
                    className={`w-3.5 h-3.5 shrink-0 transition-colors ${
                      done ? "text-[#19C370]" : "text-slate-600"
                    }`}
                  />
                  <span className="truncate">{item.label}</span>
                </div>
              );
            })}
          </div>

          {/* Rotating In-Flight Relocation Briefing Dispatch */}
          <div className="relative rounded-xl bg-[#101829] border border-[#263652] px-4 py-3">
            <div className="flex items-center gap-2 font-mono text-[10px] uppercase tracking-widest text-amber-400 mb-1">
              <Sparkles className="w-3 h-3" />
              {isPidgin ? "In-Flight Relocation Intel" : "In-Flight Relocation Briefing"}
            </div>
            <AnimatePresence mode="wait">
              <motion.p
                key={dispatchIdx}
                initial={{ opacity: 0, y: 5 }}
                animate={{ opacity: 1, y: 0 }}
                exit={{ opacity: 0, y: -5 }}
                transition={{ duration: 0.3 }}
                className="text-xs sm:text-sm text-slate-200 leading-relaxed"
              >
                {briefingCards[dispatchIdx]}
              </motion.p>
            </AnimatePresence>
          </div>

          {/* Progress Bar + Live Cockpit Status + Optional Skip */}
          <div className="relative space-y-2.5 pt-2 border-t border-[#1E2B40]">
            <div className="h-2.5 w-full rounded-full bg-[#070B12] overflow-hidden border border-[#22314A]">
              <div
                style={{ width: `${Math.max(4, Math.round(progress * 100))}%` }}
                className="h-full bg-gradient-to-r from-[#008751] via-[#19C370] to-[#F59E0B] rounded-full transition-[width] duration-150 ease-linear"
              />
            </div>

            <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-2">
              <div className="flex items-center gap-2 min-w-0">
                <Radio className="w-3.5 h-3.5 text-[#19C370] shrink-0 animate-pulse" />
                <AnimatePresence mode="wait">
                  <motion.p
                    key={phaseIdx}
                    initial={{ opacity: 0, y: 4 }}
                    animate={{ opacity: 1, y: 0 }}
                    exit={{ opacity: 0, y: -4 }}
                    transition={{ duration: 0.25 }}
                    className="font-mono text-[11px] sm:text-xs text-slate-200 leading-snug"
                  >
                    {statusLines[phaseIdx]}
                  </motion.p>
                </AnimatePresence>
              </div>

              {isReadyToLand && progress < 0.98 && (
                <button
                  type="button"
                  onClick={handleSkip}
                  className="shrink-0 inline-flex items-center justify-center gap-1.5 px-3 py-1.5 rounded-lg bg-[#162236] hover:bg-[#1E2F4A] border border-[#2E4263] font-mono text-[11px] font-semibold text-slate-200 hover:text-white transition-colors"
                >
                  <FastForward className="w-3.5 h-3.5 text-[#19C370]" />
                  {isPidgin ? "Skip & Land Now" : "Skip Flight"}
                </button>
              )}
            </div>
          </div>
        </motion.div>
      </motion.div>
    </AnimatePresence>
  );
}
