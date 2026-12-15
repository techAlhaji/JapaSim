"use client";

import React, { useEffect, useMemo, useState } from "react";
import {
  AlertCircle,
  ArrowRight,
  Briefcase,
  Compass,
  GraduationCap,
  Info,
  Loader2,
  Plane,
  PlaneTakeoff,
  Radar,
  RefreshCw,
  RotateCcw,
  Search,
  ShieldAlert,
} from "lucide-react";
import SimulationDashboard from "@/components/SimulationDashboard";
import VerdictCard from "@/components/VerdictCard";
import SafeImage from "@/components/SafeImage";
import {
  DemoPreset,
  DestinationProfile,
  LanguageType,
  PathwayType,
  SimulationState,
  VerdictResponse,
} from "@/lib/types";
import {
  fetchCitiesCatalog,
  fetchVerdict,
  formatCurrency,
  formatNaira,
  resolveCustomDestination,
  startSimulation,
  stepSimulation,
} from "@/lib/api";

// Matched 1:1 with backend DEMO_PRESETS to prevent hydration text flicker
const FALLBACK_PRESETS: DemoPreset[] = [
  {
    id: "preset_manchester_student",
    badge: "🇬🇧 UK Study Visa",
    title: "Student in Manchester — ₦18M",
    subtitle: "20-hr work cap vs. winter heating & rent burn",
    destination: "manchester",
    starting_naira: 18_000_000,
    pathway: "student",
    language: "english",
  },
  {
    id: "preset_toronto_hunter",
    badge: "🇨🇦 Express Entry / OWP",
    title: "Job Hunter in Toronto — ₦25M",
    subtitle: "Racing C$2,040/mo burn vs. 'Canadian Experience'",
    destination: "toronto",
    starting_naira: 25_000_000,
    pathway: "job_hunter",
    language: "english",
  },
  {
    id: "preset_berlin_worker",
    badge: "🇩🇪 EU Blue Card",
    title: "Skilled Worker in Berlin — ₦14M",
    subtitle: "3-month Kaution crunch + Tax Class VI + Pidgin mode",
    destination: "berlin",
    starting_naira: 14_000_000,
    pathway: "relocating_with_job",
    language: "pidgin",
  },
];

const NAIRA_STACKS = [
  { label: "₦10M", value: 10_000_000 },
  { label: "₦14M", value: 14_000_000 },
  { label: "₦18M", value: 18_000_000 },
  { label: "₦25M", value: 25_000_000 },
  { label: "₦35M", value: 35_000_000 },
  { label: "₦50M", value: 50_000_000 },
];

const GLOBAL_COORDINATE_SAMPLES = [
  "Lisbon, Portugal",
  "Doha, Qatar",
  "Warsaw, Poland",
  "Calgary, Canada",
  "Tokyo, Japan",
  "Johannesburg, South Africa",
];

const MIN_NAIRA_EXCLUSIVE = 500_000;
const MAX_NAIRA_INCLUSIVE = 500_000_000;

const CITY_IMAGE_MAP: Record<string, string> = {
  manchester: "/images/cities/manchester.webp",
  toronto: "/images/cities/toronto.webp",
  berlin: "/images/cities/berlin.webp",
  houston: "/images/cities/houston.webp",
  dubai: "/images/cities/dubai.webp",
  dublin: "/images/cities/dublin.webp",
  sydney: "/images/cities/sydney.webp",
  kigali: "/images/cities/kigali.webp",
};

export default function HomePage() {
  const [phase, setPhase] = useState<
    "setup" | "playing" | "verdict" | "verdict_error"
  >("setup");

  const [featuredCities, setFeaturedCities] = useState<DestinationProfile[]>([]);
  const [presets, setPresets] = useState<DemoPreset[]>(FALLBACK_PRESETS);

  const [selectedCityId, setSelectedCityId] = useState<string>("manchester");
  const [customQuery, setCustomQuery] = useState<string>("");
  const [customProfile, setCustomProfile] =
    useState<DestinationProfile | null>(null);
  const [isResolvingCustom, setIsResolvingCustom] = useState<boolean>(false);

  const [startingNaira, setStartingNaira] = useState<number>(18_000_000);
  const [pathway, setPathway] = useState<PathwayType>("student");
  const [language, setLanguage] = useState<LanguageType>("english");

  const [simState, setSimState] = useState<SimulationState | null>(null);
  const [lastStepSummary, setLastStepSummary] = useState<string | null>(null);
  const [verdict, setVerdict] = useState<VerdictResponse | null>(null);

  const [isStarting, setIsStarting] = useState<boolean>(false);
  const [isStepping, setIsStepping] = useState<boolean>(false);
  const [isGeneratingVerdict, setIsGeneratingVerdict] =
    useState<boolean>(false);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);

  useEffect(() => {
    let mounted = true;
    fetchCitiesCatalog()
      .then((data) => {
        if (!mounted) return;
        if (data.featured_cities?.length) {
          setFeaturedCities(data.featured_cities);
        }
        if (data.presets?.length) {
          setPresets(data.presets);
        }
      })
      .catch((err) => {
        console.warn("Catalog fetch warning:", err);
      });
    return () => {
      mounted = false;
    };
  }, []);

  // Determine whether user typed a custom destination that hasn't been resolved yet
  const typedCustom = customQuery.trim();

  const directMatchedFeatured = useMemo(() => {
    if (!typedCustom) return null;
    const norm = typedCustom.toLowerCase();
    return (
      featuredCities.find(
        (c) =>
          c.id.toLowerCase() === norm ||
          c.city_name.toLowerCase() === norm ||
          `${c.city_name}, ${c.country}`.toLowerCase() === norm
      ) || null
    );
  }, [featuredCities, typedCustom]);

  const isUnprofiledCustom = useMemo(() => {
    if (!typedCustom) return false;
    if (directMatchedFeatured) return false;
    if (
      customProfile &&
      selectedCityId === customProfile.id &&
      (`${customProfile.city_name}, ${customProfile.country}`.toLowerCase() ===
        typedCustom.toLowerCase() ||
        customProfile.city_name.toLowerCase() === typedCustom.toLowerCase())
    ) {
      return false;
    }
    return true;
  }, [typedCustom, directMatchedFeatured, customProfile, selectedCityId]);

  const activeProfile: DestinationProfile | null = useMemo(() => {
    if (isUnprofiledCustom) {
      return null;
    }
    if (directMatchedFeatured) {
      return directMatchedFeatured;
    }
    if (customProfile && selectedCityId === customProfile.id) {
      return customProfile;
    }
    return featuredCities.find((c) => c.id === selectedCityId) || null;
  }, [
    isUnprofiledCustom,
    directMatchedFeatured,
    customProfile,
    selectedCityId,
    featuredCities,
  ]);

  // Inline Naira validation
  const nairaValidationError = useMemo(() => {
    if (!Number.isFinite(startingNaira) || startingNaira <= MIN_NAIRA_EXCLUSIVE) {
      return "Enter more than ₦500,000 (e.g. ₦1,000,000+) to file a valid flight plan.";
    }
    if (startingNaira > MAX_NAIRA_INCLUSIVE) {
      return "Maximum supported capital for a single simulation run is ₦500,000,000.";
    }
    return null;
  }, [startingNaira]);

  const handleResolveCustom = async (queryOverride?: string) => {
    const target = (queryOverride ?? customQuery).trim();
    if (!target) return;
    setErrorMsg(null);
    setIsResolvingCustom(true);
    try {
      const resolved = await resolveCustomDestination(target);
      setCustomProfile(resolved);
      setSelectedCityId(resolved.id);
      setCustomQuery(`${resolved.city_name}, ${resolved.country}`);
    } catch (err) {
      setErrorMsg(
        err instanceof Error
          ? err.message
          : "Could not resolve destination corridor. Verify backend is running on port 8000."
      );
    } finally {
      setIsResolvingCustom(false);
    }
  };

  const loadVerdictForState = async (completedState: SimulationState) => {
    setErrorMsg(null);
    setIsGeneratingVerdict(true);
    try {
      const v = await fetchVerdict(completedState);
      setVerdict(v);
      setPhase("verdict");
    } catch (err) {
      setErrorMsg(
        err instanceof Error
          ? err.message
          : "Failed to compile final black-box debrief."
      );
      setPhase("verdict_error");
    } finally {
      setIsGeneratingVerdict(false);
    }
  };

  const transitionToEndOrPlay = async (
    nextState: SimulationState,
    summary?: string | null
  ) => {
    setSimState(nextState);
    setLastStepSummary(summary || null);

    if (nextState.status !== "active") {
      await loadVerdictForState(nextState);
    } else {
      setPhase("playing");
    }
  };

  const handleStartSimulation = async (override?: {
    destination: string;
    starting_naira: number;
    pathway: PathwayType;
    language: LanguageType;
    resolved_profile?: DestinationProfile | null;
  }) => {
    if (!override && nairaValidationError) {
      setErrorMsg(nairaValidationError);
      return;
    }

    setErrorMsg(null);
    setIsStarting(true);
    try {
      const destinationToSend = override
        ? override.destination
        : isUnprofiledCustom
        ? typedCustom
        : activeProfile
        ? `${activeProfile.city_name}, ${activeProfile.country}`
        : selectedCityId;

      const resolvedToSend = override
        ? override.resolved_profile
        : isUnprofiledCustom
        ? null
        : activeProfile;

      const turn = await startSimulation({
        destination: destinationToSend,
        starting_naira: override ? override.starting_naira : startingNaira,
        pathway: override ? override.pathway : pathway,
        language: override ? override.language : language,
        resolved_profile: resolvedToSend,
      });

      await transitionToEndOrPlay(turn.state, turn.last_step_summary);
    } catch (err) {
      setErrorMsg(
        err instanceof Error
          ? err.message
          : "Could not reach JapaSim backend on http://localhost:8000."
      );
    } finally {
      setIsStarting(false);
    }
  };

  const handleLaunchPreset = (preset: DemoPreset) => {
    setStartingNaira(preset.starting_naira);
    setPathway(preset.pathway);
    setLanguage(preset.language);
    setSelectedCityId(preset.destination);
    setCustomQuery("");
    const matched =
      featuredCities.find((c) => c.id === preset.destination) || null;
    handleStartSimulation({
      destination: preset.destination,
      starting_naira: preset.starting_naira,
      pathway: preset.pathway,
      language: preset.language,
      resolved_profile: matched,
    });
  };

  const handleSelectChoice = async (choiceId: "A" | "B" | "C") => {
    if (!simState || isStepping) return;
    setErrorMsg(null);
    setIsStepping(true);
    try {
      const turn = await stepSimulation({
        state: simState,
        choice_id: choiceId,
      });
      await transitionToEndOrPlay(turn.state, turn.last_step_summary);
    } catch (err) {
      setErrorMsg(
        err instanceof Error ? err.message : "Failed to process month maneuver."
      );
    } finally {
      setIsStepping(false);
    }
  };

  const handleReset = () => {
    setSimState(null);
    setVerdict(null);
    setLastStepSummary(null);
    setErrorMsg(null);
    setPhase("setup");
  };

  // Loading state while generating final Verdict
  if (isGeneratingVerdict) {
    return (
      <div className="min-h-screen bg-cockpit flex flex-col items-center justify-center px-4">
        <div className="bg-cockpit-bay border border-cockpit-bezel shadow-bay rounded-2xl p-8 max-w-md w-full text-center space-y-4">
          <div className="w-12 h-12 rounded-xl bg-signal-green-tint border border-signal-green-border flex items-center justify-center mx-auto">
            <Loader2 className="w-6 h-6 text-signal-green-bright animate-spin" />
          </div>
          <p className="font-mono text-xs uppercase tracking-widest text-signal-green-bright">
            Black-Box Flight Recorder
          </p>
          <h2 className="font-display text-2xl font-bold text-telemetry-bright">
            Compiling Year-1 Debrief...
          </h2>
          <p className="text-sm text-telemetry-muted leading-relaxed">
            Auditing largest cash drains, strain telemetry, and calculating the
            exact Naira reserve buffer required for this corridor.
          </p>
        </div>
      </div>
    );
  }

  // Dedicated Recovery Screen if Verdict API call fails (prevents end-of-run soft-lock)
  if (phase === "verdict_error" && simState) {
    const monthsDone = simState.history.filter((h) => h.month >= 1).length;
    const survived = simState.status === "survived";
    return (
      <div className="min-h-screen bg-cockpit flex flex-col items-center justify-center px-4 py-10">
        <div className="bg-cockpit-bay border border-cockpit-bezel shadow-bay rounded-2xl p-6 sm:p-8 max-w-lg w-full space-y-6">
          <div className="flex items-start gap-3">
            <div className="w-10 h-10 rounded-xl bg-signal-amber-tint border border-signal-amber-border flex items-center justify-center shrink-0">
              <AlertCircle className="w-5 h-5 text-signal-amber" />
            </div>
            <div>
              <p className="font-mono text-xs uppercase tracking-wider text-signal-amber">
                Debrief Link Interrupted
              </p>
              <h2 className="font-display text-xl font-bold text-telemetry-bright mt-0.5">
                Your 12-Month Run Is Saved Locally
              </h2>
              <p className="text-sm text-telemetry-muted mt-1">
                {errorMsg ||
                  "The final verdict request timed out, but none of your simulation progress was lost."}
              </p>
            </div>
          </div>

          <div className="bg-cockpit border border-cockpit-bezel rounded-xl p-4 grid grid-cols-3 gap-3 font-mono text-xs">
            <div>
              <p className="text-telemetry-muted">STATUS</p>
              <p
                className={`font-bold mt-1 ${
                  survived ? "text-signal-green-bright" : "text-signal-red"
                }`}
              >
                {survived ? "SURVIVED" : "TERMINATED"}
              </p>
            </div>
            <div>
              <p className="text-telemetry-muted">MONTHS</p>
              <p className="font-bold text-telemetry-bright mt-1">
                {monthsDone} / 12
              </p>
            </div>
            <div>
              <p className="text-telemetry-muted">CLOSING CASH</p>
              <p className="font-bold text-telemetry-bright mt-1">
                {formatCurrency(
                  simState.balance_local,
                  simState.currency_symbol,
                  false,
                  {
                    currencyCode: simState.currency_code,
                    destinationId: simState.city_id,
                  }
                )}
              </p>
            </div>
          </div>

          <div className="flex flex-col sm:flex-row gap-3">
            <button
              type="button"
              onClick={() => loadVerdictForState(simState)}
              className="flex-1 py-3 px-4 rounded-xl bg-signal-green hover:bg-signal-green-bright text-cockpit font-bold text-sm transition inline-flex items-center justify-center gap-2"
            >
              <RefreshCw className="w-4 h-4" />
              Retry Verdict Debrief
            </button>
            <button
              type="button"
              onClick={handleReset}
              className="py-3 px-4 rounded-xl bg-cockpit-elevated hover:bg-cockpit-hover border border-cockpit-bezel text-telemetry-bright font-semibold text-sm transition inline-flex items-center justify-center gap-2"
            >
              <RotateCcw className="w-4 h-4" />
              New Flight Plan
            </button>
          </div>
        </div>
      </div>
    );
  }

  if (phase === "verdict" && simState && verdict) {
    return (
      <VerdictCard
        state={simState}
        verdict={verdict}
        onPlayAgain={handleReset}
      />
    );
  }

  if (phase === "playing" && simState) {
    return (
      <>
        {errorMsg && (
          <div className="max-w-7xl mx-auto px-4 pt-4">
            <div className="bg-signal-red-tint border border-signal-red-border text-red-200 rounded-xl px-4 py-3 text-sm font-medium flex items-center justify-between gap-3">
              <div className="flex items-center gap-2.5">
                <AlertCircle className="w-4 h-4 text-signal-red shrink-0" />
                <span>{errorMsg}</span>
              </div>
              <button
                type="button"
                onClick={() => setErrorMsg(null)}
                className="text-xs font-mono underline text-red-300 hover:text-white shrink-0"
              >
                Dismiss
              </button>
            </div>
          </div>
        )}
        <SimulationDashboard
          state={simState}
          lastStepSummary={lastStepSummary}
          isStepping={isStepping}
          onSelectChoice={handleSelectChoice}
          onReset={handleReset}
        />
      </>
    );
  }

  // Boarding Pass Pre-Flight Preview Math
  const validNaira = nairaValidationError ? 0 : startingNaira;
  const previewConverted =
    activeProfile && validNaira > 0 ? validNaira / activeProfile.fx_rate : null;
  const previewOpeningBalance =
    activeProfile && previewConverted !== null
      ? previewConverted - activeProfile.upfront_cost_local
      : null;
  const upfrontBitePercent =
    activeProfile && previewConverted && previewConverted > 0
      ? Math.min(
          100,
          Math.max(
            4,
            Math.round(
              (activeProfile.upfront_cost_local / previewConverted) * 100
            )
          )
        )
      : 0;

  const estMonthlyIncome = activeProfile
    ? activeProfile.pathway_income[pathway] || 0
    : 0;
  const estNetMonthly = activeProfile
    ? estMonthlyIncome - activeProfile.monthly_burn_local
    : 0;

  return (
    <div className="min-h-screen bg-cockpit text-telemetry-bright pb-28 lg:pb-14">
      {/* Top Avionics Masthead */}
      <header className="bg-cockpit-bay/95 backdrop-blur-sm border-b border-cockpit-bezel sticky top-0 z-30">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 h-16 flex items-center justify-between gap-3">
          <div className="flex items-center gap-3">
            <div className="w-9 h-9 rounded-lg bg-signal-naija border border-signal-green-bright/40 flex items-center justify-center text-white">
              <PlaneTakeoff className="w-4 h-4" />
            </div>
            <div>
              <div className="flex items-center gap-2.5">
                <span className="font-display font-bold text-lg sm:text-xl tracking-tight text-white">
                  JapaSim
                </span>
                <span className="hidden md:inline-flex items-center gap-1.5 font-mono text-[11px] uppercase tracking-wider px-2.5 py-0.5 rounded bg-cockpit-elevated border border-cockpit-bezel text-telemetry-muted">
                  <span className="w-1.5 h-1.5 rounded-full bg-signal-green-bright" />
                  DNMM · LAGOS DEPARTURE
                </span>
              </div>
            </div>
          </div>

          {/* Language Comms Mode Switch */}
          <div
            role="group"
            aria-label="Simulation narrative language"
            className="inline-flex items-center bg-cockpit border border-cockpit-bezel rounded-lg p-1"
          >
            <button
              type="button"
              aria-pressed={language === "english"}
              onClick={() => setLanguage("english")}
              className={`px-3 py-1.5 rounded-md text-xs sm:text-sm font-semibold transition ${
                language === "english"
                  ? "bg-cockpit-elevated text-white border border-cockpit-bezel"
                  : "text-telemetry-muted hover:text-white"
              }`}
            >
              🇬🇧 English
            </button>
            <button
              type="button"
              aria-pressed={language === "pidgin"}
              onClick={() => setLanguage("pidgin")}
              className={`px-3 py-1.5 rounded-md text-xs sm:text-sm font-semibold transition ${
                language === "pidgin"
                  ? "bg-signal-naija text-white"
                  : "text-telemetry-muted hover:text-white"
              }`}
            >
              🇳🇬 Pidgin
            </button>
          </div>
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-4 sm:px-6 pt-7 sm:pt-9 space-y-8">
        {/* Mission Brief Hero with Cinematic Lagos Departure Runway Backdrop */}
        <section className="space-y-6">
          <div className="relative overflow-hidden rounded-2xl border border-cockpit-bezel bg-cockpit-bay shadow-bay p-6 sm:p-9">
            <SafeImage
              src="/images/hero-runway-los.webp"
              alt="Lagos international airport departure runway at nightfall"
              sizes="(max-width: 1280px) 100vw, 1280px"
              priority
              className="object-cover object-center opacity-50"
            />
            <div
              aria-hidden="true"
              className="absolute inset-0 bg-gradient-to-r from-cockpit via-cockpit/85 to-cockpit/35"
            />
            <div
              aria-hidden="true"
              className="absolute inset-0 bg-gradient-to-t from-cockpit/90 via-transparent to-cockpit/30"
            />

            <div className="relative z-10 max-w-2xl space-y-3">
              <div className="inline-flex items-center gap-2 font-mono text-[11px] uppercase tracking-widest px-2.5 py-1 rounded bg-cockpit/85 border border-signal-green-border text-signal-green-bright font-semibold">
                <span className="w-1.5 h-1.5 rounded-full bg-signal-green-bright" />
                DNMM · LAGOS DEPARTURE · 12-MONTH RUNWAY TELEMETRY
              </div>
              <h1 className="font-display text-3xl sm:text-5xl font-bold tracking-tight text-white leading-[1.1]">
                How many months can your{" "}
                <span className="text-signal-green-bright">Naira</span> keep you
                airborne abroad?
              </h1>
              <p className="text-base sm:text-lg text-telemetry-secondary leading-relaxed">
                Convert your Naira bankroll, absorb Day-1 flights and tenancy
                deposits, and navigate 12 months of visa work caps, winter
                tariffs, tax shocks, and urgent 2 AM remittances back to Lagos.
              </p>
            </div>
          </div>

          {/* 3 Pre-Filed Flight Plans (1-Click Presets) */}
          <div className="space-y-2.5">
            <div className="flex items-center justify-between">
              <h2 className="font-mono text-xs uppercase tracking-widest text-telemetry-muted font-semibold">
                Pre-Filed Flight Plans · 1-Click Launch
              </h2>
              <span className="hidden sm:inline font-mono text-xs text-telemetry-dim">
                Select a benchmark manifest to launch immediately
              </span>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-3 gap-3.5">
              {presets.map((preset, idx) => (
                <button
                  key={preset.id}
                  type="button"
                  onClick={() => handleLaunchPreset(preset)}
                  disabled={isStarting}
                  className="group text-left bg-cockpit-bay hover:bg-cockpit-elevated border border-cockpit-bezel hover:border-signal-green rounded-xl p-4 sm:p-5 shadow-bay transition-all flex flex-col justify-between disabled:opacity-50"
                >
                  <div className="w-full">
                    <div className="flex items-center justify-between gap-2 mb-3">
                      <span className="font-mono text-[11px] font-semibold px-2.5 py-0.5 rounded bg-cockpit border border-cockpit-bezel text-telemetry-secondary">
                        PLAN 0{idx + 1} · {preset.badge}
                      </span>
                      <span className="inline-flex items-center gap-1 font-mono text-xs font-bold text-signal-green-bright group-hover:translate-x-0.5 transition">
                        LAUNCH <ArrowRight className="w-3.5 h-3.5" />
                      </span>
                    </div>
                    <h3 className="font-display text-lg font-bold text-white group-hover:text-signal-green-bright transition">
                      {preset.title}
                    </h3>
                    <p className="text-sm text-telemetry-muted mt-1 leading-snug">
                      {preset.subtitle}
                    </p>
                  </div>
                </button>
              ))}
            </div>
          </div>
        </section>

        {errorMsg && (
          <div
            role="alert"
            className="bg-signal-red-tint border border-signal-red-border text-red-200 rounded-xl px-4 py-3.5 text-sm font-medium flex items-center gap-3"
          >
            <AlertCircle className="w-5 h-5 text-signal-red shrink-0" />
            <span>{errorMsg}</span>
          </div>
        )}

        {/* Main Split Desk: Flight Configurator (Left 7) + Ivory Boarding Pass (Right 5) */}
        <section className="grid grid-cols-1 lg:grid-cols-12 gap-7 items-start">
          {/* Left 7 Cols: Flight Plan Configurator */}
          <div className="lg:col-span-7 bg-cockpit-bay border border-cockpit-bezel rounded-2xl shadow-bay divide-y divide-cockpit-bezel">
            {/* 01. Destination Vector */}
            <div className="p-5 sm:p-7 space-y-4">
              <div className="flex flex-wrap items-baseline justify-between gap-2">
                <label
                  htmlFor="destination-search"
                  className="font-display text-lg font-bold text-white flex items-center gap-2"
                >
                  <span className="font-mono text-xs px-2 py-0.5 rounded bg-cockpit border border-cockpit-bezel text-signal-green-bright">
                    01
                  </span>
                  Destination Corridor
                </label>
                <span className="font-mono text-xs text-telemetry-muted">
                  Any city or country worldwide
                </span>
              </div>

              {/* Global Radar Search */}
              <div className="flex flex-col sm:flex-row gap-2.5">
                <div className="relative flex-1">
                  <Search className="w-4 h-4 text-telemetry-muted absolute left-3.5 top-1/2 -translate-y-1/2" />
                  <input
                    id="destination-search"
                    type="text"
                    value={customQuery}
                    onChange={(e) => setCustomQuery(e.target.value)}
                    onKeyDown={(e) => {
                      if (e.key === "Enter") {
                        e.preventDefault();
                        handleResolveCustom();
                      }
                    }}
                    placeholder="Search any city or country (e.g. Doha, Lisbon, Warsaw, Calgary, Tokyo)..."
                    className="w-full bg-cockpit border border-cockpit-bezel focus:border-signal-green rounded-xl pl-10 pr-4 py-3 text-sm sm:text-base text-white placeholder:text-telemetry-dim outline-none transition"
                  />
                </div>
                <button
                  type="button"
                  onClick={() => handleResolveCustom()}
                  disabled={isResolvingCustom || !typedCustom}
                  className="px-4 py-3 rounded-xl bg-cockpit-elevated hover:bg-cockpit-hover border border-cockpit-bezel hover:border-signal-green text-white text-sm font-semibold transition disabled:opacity-40 shrink-0 inline-flex items-center justify-center gap-2"
                >
                  {isResolvingCustom ? (
                    <>
                      <Loader2 className="w-4 h-4 animate-spin text-signal-green-bright" />
                      Profiling...
                    </>
                  ) : (
                    <>
                      <Radar className="w-4 h-4 text-signal-green-bright" />
                      Resolve Corridor
                    </>
                  )}
                </button>
              </div>

              {/* Sample Global Coordinates */}
              <div className="flex flex-wrap items-center gap-1.5">
                <span className="font-mono text-xs text-telemetry-dim mr-1">
                  Custom coordinates:
                </span>
                {GLOBAL_COORDINATE_SAMPLES.map((place) => (
                  <button
                    key={place}
                    type="button"
                    onClick={() => {
                      setCustomQuery(place);
                      handleResolveCustom(place);
                    }}
                    className="px-2.5 py-1 rounded-md bg-cockpit hover:bg-cockpit-elevated text-xs font-medium text-telemetry-secondary hover:text-signal-green-bright border border-cockpit-bezel transition"
                  >
                    {place}
                  </button>
                ))}
              </div>

              {/* Accessible Custom Resolved Corridor Button (Graceful Radar Fallback Visual) */}
              {customProfile &&
                !featuredCities.some((c) => c.id === customProfile.id) && (
                  <button
                    type="button"
                    onClick={() => {
                      setSelectedCityId(customProfile.id);
                      setCustomQuery(
                        `${customProfile.city_name}, ${customProfile.country}`
                      );
                    }}
                    className={`w-full text-left rounded-xl overflow-hidden border transition ${
                      selectedCityId === customProfile.id && !isUnprofiledCustom
                        ? "bg-signal-green-tint border-signal-green"
                        : "bg-cockpit border-cockpit-bezel hover:border-telemetry-dim"
                    }`}
                  >
                    {/* Purposeful Custom Corridor Avionics Banner */}
                    <div className="relative h-12 w-full bg-gradient-to-r from-cockpit-elevated via-cockpit-bay to-cockpit border-b border-cockpit-bezel/80 px-4 flex items-center justify-between overflow-hidden">
                      <svg
                        aria-hidden="true"
                        viewBox="0 0 400 48"
                        className="absolute inset-0 w-full h-full opacity-20 pointer-events-none"
                        preserveAspectRatio="none"
                      >
                        <path
                          d="M 10 42 Q 200 -8 390 42"
                          fill="none"
                          stroke="#19C370"
                          strokeWidth="1.2"
                          strokeDasharray="4 4"
                        />
                        <circle cx="10" cy="42" r="2.5" fill="#19C370" />
                        <circle cx="390" cy="42" r="2.5" fill="#F59E0B" />
                      </svg>
                      <span className="relative font-mono text-[11px] uppercase tracking-wider text-signal-amber font-semibold">
                        AI-ESTIMATED CORRIDOR · NO STATIC PHOTO REQUIRED
                      </span>
                      <span className="relative font-mono text-[11px] font-bold px-2 py-0.5 rounded bg-cockpit/90 border border-cockpit-bezel text-signal-green-bright">
                        LOS ✈ {customProfile.airport_code}
                      </span>
                    </div>

                    <div className="p-4 flex flex-wrap items-center justify-between gap-3">
                      <div className="flex items-center gap-3">
                        <span className="text-2xl">
                          {customProfile.flag_emoji}
                        </span>
                        <div>
                          <span className="font-display font-bold text-base text-white block">
                            {customProfile.city_name}, {customProfile.country}
                          </span>
                          <p className="text-xs text-telemetry-muted mt-0.5">
                            {customProfile.visa_notes}
                          </p>
                        </div>
                      </div>
                      <div className="text-right font-mono text-xs">
                        <p className="font-bold text-signal-green-bright">
                          1 {customProfile.currency_code} = ₦
                          {customProfile.fx_rate.toLocaleString()}
                        </p>
                        <p className="text-telemetry-muted mt-0.5">
                          Burn:{" "}
                          {formatCurrency(
                            customProfile.monthly_burn_local,
                            customProfile.currency_symbol,
                            false,
                            {
                              currencyCode: customProfile.currency_code,
                              destinationId: customProfile.id,
                            }
                          )}
                          /mo
                        </p>
                      </div>
                    </div>
                  </button>
                )}

              {/* 8 Curated Corridor Tiles with Recognizable Dusk Cityscapes */}
              <div className="space-y-2 pt-1">
                <div className="flex items-center justify-between text-xs text-telemetry-muted">
                  <span>Pre-indexed Japa corridors (Curated Benchmarks):</span>
                </div>
                <div className="grid grid-cols-2 sm:grid-cols-4 gap-2.5">
                  {featuredCities.map((city) => {
                    const selected =
                      !isUnprofiledCustom &&
                      (directMatchedFeatured?.id === city.id ||
                        (!directMatchedFeatured && selectedCityId === city.id));
                    const cityImg = CITY_IMAGE_MAP[city.id] || "";
                    return (
                      <button
                        key={city.id}
                        type="button"
                        aria-pressed={selected}
                        onClick={() => {
                          setSelectedCityId(city.id);
                          setCustomQuery("");
                        }}
                        className={`group text-left rounded-xl overflow-hidden border transition-all ${
                          selected
                            ? "bg-signal-green-tint border-signal-green ring-1 ring-signal-green/40"
                            : "bg-cockpit hover:bg-cockpit-elevated border-cockpit-bezel hover:border-telemetry-dim"
                        }`}
                      >
                        {/* City Landmark Photo Strip */}
                        <div className="relative h-24 w-full bg-cockpit-elevated overflow-hidden">
                          <SafeImage
                            src={cityImg}
                            alt={`${city.city_name}, ${city.country} dusk skyline`}
                            sizes="(max-width: 640px) 50vw, 200px"
                            className="object-cover object-center group-hover:scale-105 transition-transform duration-300"
                          />
                          <div
                            aria-hidden="true"
                            className="absolute inset-0 bg-gradient-to-t from-cockpit via-cockpit/35 to-cockpit/15"
                          />
                          <div className="absolute top-2 inset-x-2 flex items-center justify-between">
                            <span className="text-base drop-shadow">
                              {city.flag_emoji}
                            </span>
                            <span
                              className={`font-mono text-[10px] font-bold px-1.5 py-0.5 rounded backdrop-blur-sm ${
                                selected
                                  ? "bg-signal-green text-cockpit"
                                  : "bg-cockpit/80 text-telemetry-bright border border-white/15"
                              }`}
                            >
                              {city.airport_code}
                            </span>
                          </div>
                        </div>

                        {/* Solid High-Contrast Financial Footer */}
                        <div className="p-2.5">
                          <p className="font-display font-bold text-sm text-white truncate">
                            {city.city_name}
                          </p>
                          <p className="text-[11px] text-telemetry-muted truncate">
                            {city.country}
                          </p>
                          <div className="mt-2 pt-1.5 border-t border-cockpit-bezel/80 flex items-center justify-between font-mono text-[11px]">
                            <span className="text-signal-green-bright font-semibold">
                              ₦{city.fx_rate.toLocaleString()}
                            </span>
                            <span className="text-telemetry-muted">
                              {formatCurrency(
                                city.monthly_burn_local,
                                city.currency_symbol,
                                false,
                                {
                                  currencyCode: city.currency_code,
                                  destinationId: city.id,
                                  includeDecimals: false,
                                }
                              )}
                              /m
                            </span>
                          </div>
                        </div>
                      </button>
                    );
                  })}
                </div>
              </div>
            </div>

            {/* 02. Pre-Departure Naira Fuel */}
            <div className="p-5 sm:p-7 space-y-4">
              <div className="flex flex-wrap items-baseline justify-between gap-2">
                <label
                  htmlFor="naira-capital-input"
                  className="font-display text-lg font-bold text-white flex items-center gap-2"
                >
                  <span className="font-mono text-xs px-2 py-0.5 rounded bg-cockpit border border-cockpit-bezel text-signal-green-bright">
                    02
                  </span>
                  Pre-Departure Naira Savings
                </label>
                <span className="font-mono text-2xl font-bold text-signal-green-bright tabular-nums">
                  {Number.isFinite(startingNaira)
                    ? formatNaira(startingNaira, false)
                    : "₦0"}
                </span>
              </div>

              <input
                id="naira-capital-slider"
                type="range"
                aria-label="Starting Naira savings slider"
                min={5_000_000}
                max={60_000_000}
                step={500_000}
                value={Math.min(
                  60_000_000,
                  Math.max(5_000_000, startingNaira || 5_000_000)
                )}
                onChange={(e) => setStartingNaira(Number(e.target.value))}
                className="w-full telemetry-slider"
              />

              <div className="flex flex-col sm:flex-row gap-3 items-stretch sm:items-center justify-between">
                <div className="flex flex-wrap gap-1.5">
                  {NAIRA_STACKS.map((stack) => {
                    const active = startingNaira === stack.value;
                    return (
                      <button
                        key={stack.value}
                        type="button"
                        onClick={() => setStartingNaira(stack.value)}
                        className={`px-3 py-2 rounded-lg font-mono text-xs font-bold border transition ${
                          active
                            ? "bg-signal-green text-cockpit border-signal-green-bright"
                            : "bg-cockpit hover:bg-cockpit-elevated text-telemetry-secondary border-cockpit-bezel"
                        }`}
                      >
                        {stack.label}
                      </button>
                    );
                  })}
                </div>

                <div className="relative sm:w-52">
                  <span className="absolute left-3.5 top-1/2 -translate-y-1/2 font-mono text-sm font-bold text-signal-green-bright">
                    ₦
                  </span>
                  <input
                    id="naira-capital-input"
                    type="number"
                    min={500_000}
                    max={500_000_000}
                    step="any"
                    aria-invalid={Boolean(nairaValidationError)}
                    value={startingNaira || ""}
                    onChange={(e) => {
                      const val =
                        e.target.value === "" ? 0 : Number(e.target.value);
                      setStartingNaira(Math.max(0, val));
                    }}
                    className={`w-full bg-cockpit border rounded-xl pl-8 pr-3 py-2.5 font-mono text-sm font-bold text-white tabular-nums outline-none transition ${
                      nairaValidationError
                        ? "border-signal-red focus:border-signal-red"
                        : "border-cockpit-bezel focus:border-signal-green"
                    }`}
                  />
                </div>
              </div>

              {/* Inline Validation & High-Capital Feedback */}
              {nairaValidationError ? (
                <p
                  role="alert"
                  className="text-xs font-medium text-red-300 bg-signal-red-tint border border-signal-red-border rounded-lg px-3 py-2 flex items-center gap-2"
                >
                  <AlertCircle className="w-4 h-4 text-signal-red shrink-0" />
                  <span>{nairaValidationError}</span>
                </p>
              ) : startingNaira > 60_000_000 ? (
                <p className="text-xs font-mono text-signal-amber">
                  Custom high-capital bankroll active ({formatNaira(startingNaira, false)} · slider range ends at ₦60M).
                </p>
              ) : null}
            </div>

            {/* 03. Relocation Visa Pathway */}
            <div
              role="group"
              aria-labelledby="pathway-group-heading"
              className="p-5 sm:p-7 space-y-4"
            >
              <h3
                id="pathway-group-heading"
                className="font-display text-lg font-bold text-white flex items-center gap-2"
              >
                <span className="font-mono text-xs px-2 py-0.5 rounded bg-cockpit border border-cockpit-bezel text-signal-green-bright">
                  03
                </span>
                Visa Clearance Pathway
              </h3>

              <div className="grid grid-cols-1 sm:grid-cols-3 gap-3">
                {[
                  {
                    id: "student" as PathwayType,
                    title: "Study Visa",
                    desc: "Strict term-time work-hour cap + campus pressure",
                    icon: GraduationCap,
                  },
                  {
                    id: "job_hunter" as PathwayType,
                    title: "Job Hunter",
                    desc: "Survival gigs until landing a full-time role",
                    icon: Compass,
                  },
                  {
                    id: "relocating_with_job" as PathwayType,
                    title: "Sponsored Job",
                    desc: "Salaried, heavy onboarding tax & remittance pressure",
                    icon: Briefcase,
                  },
                ].map((item) => {
                  const Icon = item.icon;
                  const active = pathway === item.id;
                  return (
                    <button
                      key={item.id}
                      type="button"
                      aria-pressed={active}
                      onClick={() => setPathway(item.id)}
                      className={`text-left rounded-xl p-4 border transition ${
                        active
                          ? "bg-signal-green-tint border-signal-green"
                          : "bg-cockpit hover:bg-cockpit-elevated border-cockpit-bezel"
                      }`}
                    >
                      <div
                        className={`w-8 h-8 rounded-lg flex items-center justify-center mb-2.5 ${
                          active
                            ? "bg-signal-green text-cockpit"
                            : "bg-cockpit-elevated text-telemetry-muted"
                        }`}
                      >
                        <Icon className="w-4 h-4" />
                      </div>
                      <p className="font-display font-bold text-sm sm:text-base text-white">
                        {item.title}
                      </p>
                      <p className="text-xs text-telemetry-muted mt-1 leading-relaxed">
                        {item.desc}
                      </p>
                    </button>
                  );
                })}
              </div>
            </div>
          </div>

          {/* Right 5 Cols: Physical Ivory Boarding Pass & Pre-Flight Fuel Manifest */}
          <div className="lg:col-span-5 lg:sticky lg:top-24 space-y-3">
            <div className="bg-ticket text-ticket-ink rounded-2xl overflow-hidden shadow-ticket border border-ticket-rule">
              {/* Dark Avionics Crown */}
              <div className="bg-ticket-ink text-white px-6 py-5">
                <div className="flex items-center justify-between font-mono text-[11px] uppercase tracking-widest text-telemetry-muted mb-3">
                  <span>BOARDING &amp; RUNWAY MANIFEST</span>
                  <span className="text-signal-green-bright">
                    {isUnprofiledCustom
                      ? "UNPROFILED CORRIDOR"
                      : activeProfile?.is_custom
                      ? "AI-ESTIMATED"
                      : "BENCHMARK"}
                  </span>
                </div>

                <div className="flex items-center justify-between gap-3">
                  <div>
                    <p className="font-display text-3xl font-bold leading-none tracking-tight">
                      LOS
                    </p>
                    <p className="font-mono text-xs text-telemetry-muted mt-1">
                      Lagos, Nigeria
                    </p>
                  </div>

                  <div className="flex-1 flex items-center justify-center gap-2 px-2">
                    <div className="h-px flex-1 bg-cockpit-bezel" />
                    <Plane className="w-4 h-4 text-signal-green-bright shrink-0" />
                    <div className="h-px flex-1 bg-cockpit-bezel" />
                  </div>

                  <div className="text-right">
                    <p className="font-display text-3xl font-bold leading-none tracking-tight text-signal-green-bright">
                      {isUnprofiledCustom
                        ? "CUSTOM"
                        : activeProfile
                        ? activeProfile.airport_code
                        : "---"}
                    </p>
                    <p className="font-mono text-xs text-telemetry-secondary mt-1 truncate max-w-[150px]">
                      {isUnprofiledCustom
                        ? typedCustom
                        : activeProfile
                        ? `${activeProfile.flag_emoji} ${activeProfile.city_name}`
                        : "Select destination"}
                    </p>
                  </div>
                </div>
              </div>

              {/* Die-Cut Ticket Perforation with Cockpit Notches */}
              <div className="relative flex items-center bg-ticket">
                <div className="w-5 h-5 rounded-full bg-cockpit -ml-2.5 border-r border-ticket-rule" />
                <div className="flex-1 border-b-2 border-dashed border-ticket-rule mx-2" />
                <div className="w-5 h-5 rounded-full bg-cockpit -mr-2.5 border-l border-ticket-rule" />
              </div>

              {/* Ticket Body */}
              <div className="p-6 space-y-5">
                {isUnprofiledCustom ? (
                  <div className="bg-ticket-surface border border-ticket-rule rounded-xl p-5 space-y-3">
                    <div className="flex items-start gap-2.5">
                      <Radar className="w-5 h-5 text-signal-naija shrink-0 mt-0.5" />
                      <div>
                        <p className="font-display font-bold text-base text-ticket-ink">
                          Custom Destination: &ldquo;{typedCustom}&rdquo;
                        </p>
                        <p className="text-xs text-ticket-muted mt-1 leading-relaxed">
                          Preview exact local exchange rates and Day-1 rent
                          deposit costs first, or launch directly to profile on
                          takeoff.
                        </p>
                      </div>
                    </div>
                    <button
                      type="button"
                      onClick={() => handleResolveCustom()}
                      disabled={isResolvingCustom}
                      className="w-full py-2.5 px-4 rounded-lg bg-ticket-ink hover:bg-slate-800 text-white font-mono text-xs font-semibold transition inline-flex items-center justify-center gap-2"
                    >
                      {isResolvingCustom ? (
                        <>
                          <Loader2 className="w-3.5 h-3.5 animate-spin" />
                          Calculating {typedCustom} FX &amp; Deposits...
                        </>
                      ) : (
                        <>
                          <Radar className="w-3.5 h-3.5 text-signal-green-bright" />
                          Preview FX &amp; Day-1 Costs Now
                        </>
                      )}
                    </button>
                  </div>
                ) : activeProfile &&
                  previewConverted !== null &&
                  previewOpeningBalance !== null ? (
                  <>
                    {/* Accessible Day-1 Fuel Bite Gauge */}
                    <div className="space-y-2">
                      <div className="flex flex-wrap items-center justify-between gap-x-3 gap-y-1 text-xs font-mono font-bold">
                        <span className="uppercase tracking-wider text-ticket-muted">
                          Day-1 Landing Burn
                        </span>
                        <span
                          className={
                            upfrontBitePercent >= 65
                              ? "text-red-700"
                              : "text-signal-naija"
                          }
                        >
                          {upfrontBitePercent}% of Naira Bankroll
                        </span>
                      </div>

                      <div
                        role="progressbar"
                        aria-label="Percentage of starting savings consumed on Day 1"
                        aria-valuenow={upfrontBitePercent}
                        aria-valuemin={0}
                        aria-valuemax={100}
                        className="h-3.5 w-full rounded-full bg-ticket-well overflow-hidden flex p-0.5 border border-ticket-rule"
                      >
                        <div
                          style={{ width: `${upfrontBitePercent}%` }}
                          className="bg-red-600 h-full rounded-l-full transition-all duration-300"
                        />
                        <div
                          style={{ width: `${100 - upfrontBitePercent}%` }}
                          className="bg-signal-naija h-full rounded-r-full transition-all duration-300"
                        />
                      </div>

                      <div className="flex flex-wrap justify-between gap-x-3 gap-y-1 font-mono text-[11px] font-semibold">
                        <span className="text-red-700">
                          ■ Day-1 Costs (-
                          {formatCurrency(
                            activeProfile.upfront_cost_local,
                            activeProfile.currency_symbol,
                            false,
                            {
                              currencyCode: activeProfile.currency_code,
                              destinationId: activeProfile.id,
                            }
                          )}
                          )
                        </span>
                        <span className="text-signal-naija">
                          ■ Survival Cash (
                          {formatCurrency(
                            Math.max(0, previewOpeningBalance),
                            activeProfile.currency_symbol,
                            false,
                            {
                              currencyCode: activeProfile.currency_code,
                              destinationId: activeProfile.id,
                            }
                          )}
                          )
                        </span>
                      </div>
                    </div>

                    {/* Naira-First Conversion & Upfront Ledger */}
                    <div className="bg-ticket-surface border border-ticket-rule rounded-xl p-4 space-y-2 text-xs sm:text-sm">
                      <div className="flex justify-between items-baseline pb-2 border-b border-ticket-well">
                        <span className="text-ticket-muted font-medium">
                          Naira Capital (@ ₦
                          {activeProfile.fx_rate.toLocaleString()}/
                          {activeProfile.currency_code})
                        </span>
                        <div className="text-right font-mono tabular-nums">
                          <span className="font-bold text-ticket-ink">
                            {formatCurrency(
                              previewConverted,
                              activeProfile.currency_symbol,
                              false,
                              {
                                currencyCode: activeProfile.currency_code,
                                destinationId: activeProfile.id,
                              }
                            )}
                          </span>
                          <span className="block text-[11px] text-ticket-muted">
                            {formatNaira(startingNaira)}
                          </span>
                        </div>
                      </div>

                      {Object.entries(activeProfile.upfront_breakdown).map(
                        ([item, cost]) => (
                          <div
                            key={item}
                            className="flex justify-between text-xs text-ticket-muted"
                          >
                            <span className="pr-2">{item}</span>
                            <span className="font-mono font-semibold text-red-700 tabular-nums shrink-0">
                              -
                              {formatCurrency(
                                cost,
                                activeProfile.currency_symbol,
                                false,
                                {
                                  currencyCode: activeProfile.currency_code,
                                  destinationId: activeProfile.id,
                                }
                              )}
                            </span>
                          </div>
                        )
                      )}

                      <div className="pt-2.5 border-t-2 border-ticket-ink/15 flex items-baseline justify-between">
                        <div>
                          <span className="font-display font-bold text-sm sm:text-base text-ticket-ink block">
                            Month 01 Opening Runway
                          </span>
                          <span className="font-mono text-[11px] text-ticket-muted">
                            Naira eq:{" "}
                            {formatNaira(
                              previewOpeningBalance * activeProfile.fx_rate,
                              false
                            )}
                          </span>
                        </div>
                        <span
                          className={`font-mono text-xl sm:text-2xl font-bold tabular-nums ${
                            previewOpeningBalance > 0
                              ? "text-signal-naija"
                              : "text-red-700"
                          }`}
                        >
                          {formatCurrency(
                            previewOpeningBalance,
                            activeProfile.currency_symbol,
                            false,
                            {
                              currencyCode: activeProfile.currency_code,
                              destinationId: activeProfile.id,
                            }
                          )}
                        </span>
                      </div>
                    </div>

                    {/* Monthly Net Baseline Strip */}
                    <div className="bg-ticket-well/70 border border-ticket-rule rounded-xl px-4 py-3 flex items-center justify-between text-xs">
                      <div>
                        <span className="font-semibold text-ticket-ink block">
                          Monthly Baseline Flow
                        </span>
                        <span className="font-mono text-[11px] text-ticket-muted">
                          In +
                          {formatCurrency(
                            estMonthlyIncome,
                            activeProfile.currency_symbol,
                            false,
                            {
                              currencyCode: activeProfile.currency_code,
                              destinationId: activeProfile.id,
                            }
                          )}{" "}
                          vs. Burn -
                          {formatCurrency(
                            activeProfile.monthly_burn_local,
                            activeProfile.currency_symbol,
                            false,
                            {
                              currencyCode: activeProfile.currency_code,
                              destinationId: activeProfile.id,
                            }
                          )}
                        </span>
                      </div>
                      <span
                        className={`font-mono text-sm font-bold tabular-nums ${
                          estNetMonthly >= 0
                            ? "text-signal-naija"
                            : "text-amber-700"
                        }`}
                      >
                        {estNetMonthly >= 0 ? "+" : ""}
                        {formatCurrency(
                          estNetMonthly,
                          activeProfile.currency_symbol,
                          false,
                          {
                            currencyCode: activeProfile.currency_code,
                            destinationId: activeProfile.id,
                          }
                        )}
                        /mo
                      </span>
                    </div>

                    {previewOpeningBalance <= 0 && (
                      <div className="bg-red-50 border border-red-300 text-red-800 rounded-xl px-3.5 py-2.5 text-xs font-semibold flex items-start gap-2">
                        <ShieldAlert className="w-4 h-4 text-red-600 shrink-0 mt-0.5" />
                        <span>
                          {formatNaira(startingNaira)} does not cover Day-1
                          flight and rent deposit in {activeProfile.city_name}.
                          Increase Naira capital or launch to inspect the
                          arrival wipeout debrief.
                        </span>
                      </div>
                    )}
                  </>
                ) : (
                  <div className="py-6 text-center text-xs text-ticket-muted">
                    Enter valid Naira savings above to compute pre-flight
                    runway.
                  </div>
                )}

                {/* Launch Trigger */}
                <button
                  type="button"
                  onClick={() => handleStartSimulation()}
                  disabled={isStarting || Boolean(nairaValidationError)}
                  className="w-full py-4 px-5 rounded-xl bg-signal-naija hover:bg-signal-green text-white font-display font-bold text-base sm:text-lg shadow-md transition flex items-center justify-center gap-2.5 disabled:opacity-45 disabled:cursor-not-allowed"
                >
                  {isStarting ? (
                    <>
                      <Loader2 className="w-5 h-5 animate-spin" />
                      Initiating Month 01 Telemetry...
                    </>
                  ) : (
                    <>
                      <PlaneTakeoff className="w-5 h-5" />
                      Commit Flight Plan · Launch Month 01
                    </>
                  )}
                </button>
              </div>
            </div>

            {/* Data Provenance Disclaimer */}
            <p className="text-[11px] text-telemetry-dim flex items-start gap-1.5 px-1 leading-relaxed">
              <Info className="w-3.5 h-3.5 shrink-0 mt-0.5 text-telemetry-muted" />
              <span>
                Figures represent benchmark immigrant budget estimates and
                illustrative AI stress scenarios—not official financial or
                immigration legal advice.
              </span>
            </p>
          </div>
        </section>
      </main>

      {/* Deliberate Mobile Sticky Pre-Flight Dock (< lg screens) */}
      <div className="lg:hidden fixed bottom-0 inset-x-0 z-30 bg-cockpit-bay/95 backdrop-blur-md border-t border-cockpit-bezel px-4 py-3">
        <div className="max-w-xl mx-auto flex items-center justify-between gap-3">
          <div className="min-w-0">
            <p className="font-mono text-[11px] text-telemetry-muted truncate">
              LOS ✈{" "}
              {isUnprofiledCustom
                ? typedCustom
                : activeProfile
                ? `${activeProfile.airport_code} (${activeProfile.city_name})`
                : "---"}
            </p>
            <p className="font-mono text-sm font-bold text-white truncate tabular-nums">
              {activeProfile && previewOpeningBalance !== null
                ? `M1 Runway: ${formatCurrency(
                    previewOpeningBalance,
                    activeProfile.currency_symbol,
                    false,
                    {
                      currencyCode: activeProfile.currency_code,
                      destinationId: activeProfile.id,
                    }
                  )}`
                : formatNaira(startingNaira)}
            </p>
          </div>

          <button
            type="button"
            onClick={() => handleStartSimulation()}
            disabled={isStarting || Boolean(nairaValidationError)}
            className="px-4 py-2.5 rounded-xl bg-signal-naija hover:bg-signal-green text-white font-display font-bold text-sm shrink-0 inline-flex items-center gap-1.5 disabled:opacity-45"
          >
            {isStarting ? (
              <>
                <Loader2 className="w-4 h-4 animate-spin" />
                Starting...
              </>
            ) : (
              <>
                Launch <ArrowRight className="w-4 h-4" />
              </>
            )}
          </button>
        </div>
      </div>
    </div>
  );
}
