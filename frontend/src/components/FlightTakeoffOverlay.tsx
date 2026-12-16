"use client";

import React, { useEffect, useState } from "react";
import { motion, AnimatePresence } from "framer-motion";
import { Plane } from "lucide-react";
import type { LanguageType } from "@/lib/types";

export interface TakeoffFlightInfo {
  cityName: string;
  country: string;
  airportCode: string;
  flagEmoji: string;
  currencyCode: string;
}

interface FlightTakeoffOverlayProps {
  flight: TakeoffFlightInfo | null;
  language: LanguageType;
}

export default function FlightTakeoffOverlay({
  flight,
  language,
}: FlightTakeoffOverlayProps) {
  const [stepIdx, setStepIdx] = useState(0);

  useEffect(() => {
    if (!flight) {
      setStepIdx(0);
      return;
    }
    setStepIdx(0);
    const t1 = setTimeout(() => setStepIdx(1), 550);
    const t2 = setTimeout(() => setStepIdx(2), 1150);
    return () => {
      clearTimeout(t1);
      clearTimeout(t2);
    };
  }, [flight]);

  const statusLines =
    language === "pidgin"
      ? [
          "Plane don clear runway for Murtala Muhammed Int'l (LOS)...",
          `Dey change Naira enter ${flight?.currencyCode ?? "FX"} & commot Day-1 flight + deposit...`,
          `Dey land ${flight?.cityName ?? ""} (${flight?.airportCode ?? ""}) — Month 01 ready!`,
        ]
      : [
          "Cleared for takeoff from Murtala Muhammed Int'l (LOS)...",
          `Converting Naira bankroll to ${flight?.currencyCode ?? "FX"} & settling Day-1 landing costs...`,
          `Descending into ${flight?.cityName ?? ""} (${flight?.airportCode ?? ""}) — Initializing Month 01...`,
        ];

  return (
    <AnimatePresence>
      {flight && (
        <motion.div
          key="flight-takeoff-overlay"
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          exit={{ opacity: 0 }}
          transition={{ duration: 0.25 }}
          role="status"
          aria-live="polite"
          className="fixed inset-0 z-50 bg-[#070B12]/95 backdrop-blur-md flex flex-col items-center justify-center px-5"
        >
          <motion.div
            initial={{ scale: 0.94, opacity: 0, y: 12 }}
            animate={{ scale: 1, opacity: 1, y: 0 }}
            exit={{ scale: 0.96, opacity: 0 }}
            transition={{ duration: 0.3, ease: [0.22, 1, 0.36, 1] }}
            className="w-full max-w-xl bg-[#111826] border border-[#253147] rounded-3xl p-6 sm:p-8 shadow-2xl space-y-6 relative overflow-hidden"
          >
            {/* Subtle glowing emerald radar grid */}
            <div
              aria-hidden="true"
              className="absolute inset-0 opacity-20 pointer-events-none"
              style={{
                backgroundImage:
                  "radial-gradient(rgba(25, 195, 112, 0.35) 1px, transparent 1px)",
                backgroundSize: "20px 20px",
              }}
            />

            {/* Header badge */}
            <div className="relative flex items-center justify-between font-mono text-[11px] uppercase tracking-widest">
              <span className="inline-flex items-center gap-2 text-[#19C370] font-bold">
                <span className="w-2 h-2 rounded-full bg-[#19C370] animate-ping" />
                {language === "pidgin"
                  ? "JAPASIM FLIGHT DEY FLY"
                  : "JAPASIM FLIGHT IN PROGRESS"}
              </span>
              <span className="text-slate-400">
                LOS ✈ {flight.airportCode}
              </span>
            </div>

            {/* Animated Curved Flight Path: LOS -> Destination */}
            <div className="relative pt-2 pb-1">
              <svg
                viewBox="0 0 520 130"
                className="w-full h-28 sm:h-32 overflow-visible"
                aria-hidden="true"
              >
                {/* Faint dashed reference trajectory */}
                <path
                  d="M 46 102 Q 260 -12 474 102"
                  fill="none"
                  stroke="#253147"
                  strokeWidth="2.5"
                  strokeDasharray="6 6"
                />

                {/* Animated glowing emerald flight contrail */}
                <motion.path
                  d="M 46 102 Q 260 -12 474 102"
                  fill="none"
                  stroke="#19C370"
                  strokeWidth="3.5"
                  strokeLinecap="round"
                  strokeDasharray="480"
                  initial={{ strokeDashoffset: 480, opacity: 0.4 }}
                  animate={{ strokeDashoffset: 0, opacity: 1 }}
                  transition={{ duration: 1.55, ease: [0.22, 1, 0.36, 1] }}
                />

                {/* Origin dot (LOS) */}
                <circle cx="46" cy="102" r="6" fill="#008751" stroke="#19C370" strokeWidth="2" />
                {/* Destination dot */}
                <motion.circle
                  cx="474"
                  cy="102"
                  r="6"
                  fill="#F59E0B"
                  stroke="#FDE68A"
                  strokeWidth="2"
                  initial={{ scale: 0.6, opacity: 0.5 }}
                  animate={{ scale: [0.9, 1.25, 1], opacity: 1 }}
                  transition={{ delay: 1.2, duration: 0.5 }}
                />
              </svg>

              {/* Gliding Plane Icon synced over the flight arc */}
              <motion.div
                aria-hidden="true"
                className="absolute top-0 left-0 w-full h-28 sm:h-32 pointer-events-none"
              >
                <motion.div
                  initial={{ left: "8%", top: "74%", rotate: -24, scale: 0.9 }}
                  animate={{
                    left: ["8%", "50%", "89%"],
                    top: ["74%", "18%", "74%"],
                    rotate: [-24, 0, 24],
                    scale: [0.95, 1.2, 1.0],
                  }}
                  transition={{ duration: 1.55, ease: [0.22, 1, 0.36, 1] }}
                  className="absolute -translate-x-1/2 -translate-y-1/2 w-10 h-10 rounded-full bg-[#008751] border-2 border-[#19C370] shadow-[0_0_24px_rgba(25,195,112,0.75)] flex items-center justify-center text-white"
                >
                  <Plane className="w-5 h-5" />
                </motion.div>
              </motion.div>

              {/* Airport Codes & City Names */}
              <div className="flex items-start justify-between mt-1">
                <div>
                  <p className="font-display text-2xl sm:text-3xl font-bold text-white leading-none">
                    LOS
                  </p>
                  <p className="font-mono text-xs text-slate-400 mt-1">
                    🇳🇬 Lagos, Nigeria
                  </p>
                </div>
                <div className="text-right">
                  <p className="font-display text-2xl sm:text-3xl font-bold text-[#19C370] leading-none">
                    {flight.airportCode}
                  </p>
                  <p className="font-mono text-xs text-slate-300 mt-1">
                    {flight.flagEmoji} {flight.cityName}, {flight.country}
                  </p>
                </div>
              </div>
            </div>

            {/* Live Progress Bar & Telemetry Status */}
            <div className="relative space-y-2.5 pt-2 border-t border-[#253147]">
              <div className="h-2 w-full rounded-full bg-[#0B0F17] overflow-hidden border border-[#253147]">
                <motion.div
                  initial={{ width: "6%" }}
                  animate={{ width: "100%" }}
                  transition={{ duration: 1.65, ease: "easeInOut" }}
                  className="h-full bg-gradient-to-r from-[#008751] via-[#19C370] to-[#F59E0B] rounded-full"
                />
              </div>
              <motion.p
                key={stepIdx}
                initial={{ opacity: 0, y: 4 }}
                animate={{ opacity: 1, y: 0 }}
                className="font-mono text-xs sm:text-sm text-slate-200 text-center"
              >
                {statusLines[stepIdx]}
              </motion.p>
            </div>
          </motion.div>
        </motion.div>
      )}
    </AnimatePresence>
  );
}
