"use client";

import React, { useCallback, useEffect, useMemo, useRef, useState } from "react";
import {
  AlertCircle,
  ArrowRight,
  Briefcase,
  CheckCircle2,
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
  ShieldCheck,
} from "lucide-react";
import SimulationDashboard from "@/components/SimulationDashboard";
import VerdictCard from "@/components/VerdictCard";
import SafeImage from "@/components/SafeImage";
import PreferencesControls from "@/components/PreferencesControls";
import FlightTakeoffOverlay, {
  type TakeoffFlightInfo,
} from "@/components/FlightTakeoffOverlay";
import { useAppPreferences } from "@/components/AppPreferencesContext";
import { localizePreset } from "@/lib/i18n";
import { playSound } from "@/lib/sound";
import {
  DemoPreset,
  DestinationProfile,
  LanguageType,
  PathwayType,
  SearchableCitySummary,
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

const SUPPORTED_COUNTRY_SAMPLES = [
  "Tokyo, Japan",
  "Lisbon, Portugal",
  "Doha, Qatar",
  "Accra, Ghana",
  "Singapore",
  "Johannesburg, South Africa",
  "Stockholm, Sweden",
  "São Paulo, Brazil",
];

const SESSION_STORAGE_KEY = "japasim_active_session_v1";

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
  amsterdam: "/images/cities/amsterdam.webp",
  paris: "/images/cities/paris.webp",
  helsinki: "/images/cities/helsinki.webp",
  doha: "/images/cities/doha.webp",
  johannesburg: "/images/cities/johannesburg.webp",
  nairobi: "/images/cities/nairobi.webp",
  singapore: "/images/cities/singapore.webp",
  auckland: "/images/cities/auckland.webp",
};

export default function HomePage() {
  const { language, setLanguage, soundEnabled, t } = useAppPreferences();

  const [phase, setPhase] = useState<
    "setup" | "playing" | "verdict" | "verdict_error"
  >("setup");

  const [featuredCities, setFeaturedCities] = useState<DestinationProfile[]>([]);
  const [searchableCities, setSearchableCities] = useState<
    SearchableCitySummary[]
  >([]);
  const [totalVerifiedCountries, setTotalVerifiedCountries] =
    useState<number>(60);
  const [presets, setPresets] = useState<DemoPreset[]>(FALLBACK_PRESETS);

  const [selectedCityId, setSelectedCityId] = useState<string>("manchester");
  const [customQuery, setCustomQuery] = useState<string>("");
  const [customProfile, setCustomProfile] =
    useState<DestinationProfile | null>(null);
  const [isResolvingCustom, setIsResolvingCustom] = useState<boolean>(false);

  const [startingNaira, setStartingNaira] = useState<number>(18_000_000);
  const [pathway, setPathway] = useState<PathwayType>("student");

  const [simState, setSimState] = useState<SimulationState | null>(null);
  const [lastStepSummary, setLastStepSummary] = useState<string | null>(null);
  const [verdict, setVerdict] = useState<VerdictResponse | null>(null);

  const [isStarting, setIsStarting] = useState<boolean>(false);
  const [isStepping, setIsStepping] = useState<boolean>(false);
  const [isGeneratingVerdict, setIsGeneratingVerdict] =
    useState<boolean>(false);
  const [verdictHoldProgress, setVerdictHoldProgress] = useState<number>(0);
  const [pendingVerdict, setPendingVerdict] = useState<VerdictResponse | null>(
    null
  );
  const [takeoffFlight, setTakeoffFlight] = useState<TakeoffFlightInfo | null>(
    null
  );
  const [pendingStartTurn, setPendingStartTurn] = useState<{
    state: SimulationState;
    last_step_summary?: string | null;
  } | null>(null);
  const verdictHoldDoneRef = useRef<boolean>(false);
  const verdictCancelledRef = useRef<boolean>(false);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);
  const [sessionHydrated, setSessionHydrated] = useState<boolean>(false);

  // Restore active simulation session across browser reloads; only explicit Abort/Reset clears it.
  useEffect(() => {
    try {
      const raw = window.localStorage.getItem(SESSION_STORAGE_KEY);
      if (raw) {
        const saved = JSON.parse(raw) as {
          phase?: "setup" | "playing" | "verdict" | "verdict_error";
          simState?: SimulationState | null;
          lastStepSummary?: string | null;
          verdict?: VerdictResponse | null;
          selectedCityId?: string;
          startingNaira?: number;
          pathway?: PathwayType;
        };
        if (saved.selectedCityId) setSelectedCityId(saved.selectedCityId);
        if (typeof saved.startingNaira === "number" && Number.isFinite(saved.startingNaira)) {
          setStartingNaira(saved.startingNaira);
        }
        if (
          saved.pathway === "student" ||
          saved.pathway === "job_hunter" ||
          saved.pathway === "relocating_with_job"
        ) {
          setPathway(saved.pathway);
        }
        if (saved.simState && saved.phase && saved.phase !== "setup") {
          setSimState(saved.simState);
          setLastStepSummary(saved.lastStepSummary ?? null);
          if (saved.phase === "verdict" && saved.verdict) {
            setVerdict(saved.verdict);
            setPhase("verdict");
          } else if (saved.phase === "verdict_error") {
            setPhase("verdict_error");
          } else if (saved.simState.status === "active") {
            setPhase("playing");
          } else {
            setPhase("verdict_error");
          }
        }
      }
    } catch {
      // ignore corrupted storage
    } finally {
      setSessionHydrated(true);
    }
  }, []);

  // Persist active simulation state to localStorage so page reload never drops the user back home.
  useEffect(() => {
    if (!sessionHydrated) return;
    try {
      if (phase === "setup" || !simState) {
        window.localStorage.removeItem(SESSION_STORAGE_KEY);
      } else {
        window.localStorage.setItem(
          SESSION_STORAGE_KEY,
          JSON.stringify({
            phase,
            simState,
            lastStepSummary,
            verdict,
            selectedCityId,
            startingNaira,
            pathway,
          })
        );
      }
    } catch {
      // ignore quota / privacy-mode errors
    }
  }, [
    sessionHydrated,
    phase,
    simState,
    lastStepSummary,
    verdict,
    selectedCityId,
    startingNaira,
    pathway,
  ]);

  useEffect(() => {
    let mounted = true;
    fetchCitiesCatalog()
      .then((data) => {
        if (!mounted) return;
        if (data.featured_cities?.length) {
          setFeaturedCities(data.featured_cities);
        }
        if (data.searchable_cities?.length) {
          setSearchableCities(data.searchable_cities);
        }
        if (typeof data.total_verified_countries === "number" && data.total_verified_countries > 0) {
          setTotalVerifiedCountries(data.total_verified_countries);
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

  // Instant autocomplete matches across all 60 verified countries
  const searchSuggestions = useMemo(() => {
    const q = typedCustom.toLowerCase();
    if (!q || !searchableCities.length) return [];
    const exactMatch = searchableCities.some(
      (c) =>
        `${c.city_name}, ${c.country}`.toLowerCase() === q ||
        c.city_name.toLowerCase() === q
    );
    if (exactMatch && customProfile && selectedCityId === customProfile.id) {
      return [];
    }
    return searchableCities
      .filter(
        (c) =>
          c.city_name.toLowerCase().includes(q) ||
          c.country.toLowerCase().includes(q) ||
          c.airport_code.toLowerCase().includes(q) ||
          c.currency_code.toLowerCase().includes(q)
      )
      .slice(0, 8);
  }, [typedCustom, searchableCities, customProfile, selectedCityId]);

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

  // Inline localized Naira validation
  const nairaValidationError = useMemo(() => {
    if (!Number.isFinite(startingNaira) || startingNaira <= 0) {
      return t.capitalErrorRequired;
    }
    if (startingNaira <= MIN_NAIRA_EXCLUSIVE) {
      return t.capitalErrorLow;
    }
    if (startingNaira > MAX_NAIRA_INCLUSIVE) {
      return t.capitalErrorHigh;
    }
    return null;
  }, [startingNaira, t]);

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
        err instanceof Error ? err.message : t.apiUnreachableError
      );
    } finally {
      setIsResolvingCustom(false);
    }
  };

  const finishVerdictTransition = useCallback((v: VerdictResponse) => {
    verdictCancelledRef.current = true;
    setVerdict(v);
    setPendingVerdict(null);
    setPhase("verdict");
    setIsGeneratingVerdict(false);
  }, []);

  const loadVerdictForState = async (completedState: SimulationState) => {
    const VERDICT_HOLD_MS = 7500;
    setErrorMsg(null);
    setPendingVerdict(null);
    setVerdictHoldProgress(0);
    verdictHoldDoneRef.current = false;
    verdictCancelledRef.current = false;
    setIsGeneratingVerdict(true);

    const startTime = performance.now();
    const progressInterval = window.setInterval(() => {
      const elapsed = performance.now() - startTime;
      const pct = Math.min(100, Math.round((elapsed / VERDICT_HOLD_MS) * 100));
      setVerdictHoldProgress(pct);
    }, 100);

    try {
      const [v] = await Promise.all([
        fetchVerdict(completedState).then((res) => {
          setPendingVerdict(res);
          return res;
        }),
        new Promise<void>((resolve) => {
          window.setTimeout(() => {
            verdictHoldDoneRef.current = true;
            resolve();
          }, VERDICT_HOLD_MS);
        }),
      ]);

      window.clearInterval(progressInterval);
      if (!verdictCancelledRef.current) {
        finishVerdictTransition(v);
      }
    } catch (err) {
      window.clearInterval(progressInterval);
      if (!verdictCancelledRef.current) {
        setErrorMsg(
          err instanceof Error ? err.message : t.apiUnreachableError
        );
        setPhase("verdict_error");
        setIsGeneratingVerdict(false);
      }
    }
  };

  const transitionToEndOrPlay = useCallback(
    async (nextState: SimulationState, summary?: string | null) => {
      setSimState(nextState);
      setLastStepSummary(summary || null);

      if (nextState.status !== "active") {
        playSound(
          nextState.status === "survived" ? "victory" : "gameover",
          soundEnabled
        );
        await loadVerdictForState(nextState);
      } else {
        if (simState && nextState.month > simState.month) {
          playSound("monthAdvance", soundEnabled);
        }
        setPhase("playing");
      }
    },
    // eslint-disable-next-line react-hooks/exhaustive-deps
    [simState, soundEnabled, t.apiUnreachableError]
  );

  const handleTakeoffComplete = useCallback(() => {
    const turn = pendingStartTurn;
    setTakeoffFlight(null);
    setPendingStartTurn(null);
    setIsStarting(false);
    if (turn) {
      void transitionToEndOrPlay(turn.state, turn.last_step_summary);
    }
  }, [pendingStartTurn, transitionToEndOrPlay]);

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
    setPendingStartTurn(null);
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

      const activePathway = override ? override.pathway : pathway;
      const activeNaira = override ? override.starting_naira : startingNaira;

      const previewProfile =
        resolvedToSend ||
        featuredCities.find(
          (c) =>
            c.id === destinationToSend.toLowerCase() ||
            c.city_name.toLowerCase() === destinationToSend.toLowerCase()
        ) ||
        null;

      if (previewProfile) {
        setTakeoffFlight({
          cityId: previewProfile.id,
          cityName: previewProfile.city_name,
          country: previewProfile.country,
          airportCode: previewProfile.airport_code,
          flagEmoji: previewProfile.flag_emoji,
          currencyCode: previewProfile.currency_code,
          pathway: activePathway,
          startingNaira: activeNaira,
        });
        playSound("takeoff", soundEnabled);
      }

      const turn = await startSimulation({
        destination: destinationToSend,
        starting_naira: activeNaira,
        pathway: activePathway,
        language: override ? override.language : language,
        resolved_profile: resolvedToSend,
      });

      if (previewProfile) {
        // Hold the returned turn until the cinematic flight completes or user clicks Skip
        setPendingStartTurn({
          state: turn.state,
          last_step_summary: turn.last_step_summary,
        });
      } else {
        setTakeoffFlight({
          cityId: turn.state.city_id,
          cityName: turn.state.city_name,
          country: turn.state.country,
          airportCode: turn.state.airport_code,
          flagEmoji: turn.state.flag_emoji,
          currencyCode: turn.state.currency_code,
          pathway: activePathway,
          startingNaira: activeNaira,
        });
        playSound("takeoff", soundEnabled);
        setPendingStartTurn({
          state: turn.state,
          last_step_summary: turn.last_step_summary,
        });
      }
    } catch (err) {
      setTakeoffFlight(null);
      setPendingStartTurn(null);
      setIsStarting(false);
      setErrorMsg(
        err instanceof Error ? err.message : t.apiUnreachableError
      );
    }
  };

  const handleLaunchPreset = (preset: DemoPreset) => {
    setStartingNaira(preset.starting_naira);
    setPathway(preset.pathway);
    // Keep the user's current language choice unless they selected the Berlin Pidgin preset intentionally,
    // or apply preset language while updating preferences smoothly:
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
      // Ensure state always carries the user's latest selected language
      const payloadState: SimulationState = {
        ...simState,
        language,
      };
      const turn = await stepSimulation({
        state: payloadState,
        choice_id: choiceId,
      });
      await transitionToEndOrPlay(turn.state, turn.last_step_summary);
    } catch (err) {
      setErrorMsg(
        err instanceof Error ? err.message : t.apiUnreachableError
      );
    } finally {
      setIsStepping(false);
    }
  };

  const handleInRunLanguageChange = (nextLang: LanguageType) => {
    if (!simState) return;
    const updatedState: SimulationState = {
      ...simState,
      language: nextLang,
    };
    setSimState(updatedState);
    if (phase === "verdict") {
      // Refresh AI/deterministic narrative in the newly chosen language without resetting numbers
      void fetchVerdict(updatedState)
        .then((nextVerdict) => {
          setVerdict(nextVerdict);
        })
        .catch(() => {
          // Keep existing verdict safely on screen if network temporarily fails
        });
    }
  };

  const handleReset = () => {
    try {
      window.localStorage.removeItem(SESSION_STORAGE_KEY);
    } catch {
      // ignore storage errors
    }
    setSimState(null);
    setVerdict(null);
    setLastStepSummary(null);
    setErrorMsg(null);
    setPhase("setup");
  };

  if (!sessionHydrated) {
    return (
      <div className="min-h-screen bg-cockpit flex items-center justify-center px-4">
        <Loader2 className="w-6 h-6 text-signal-green-bright animate-spin" />
      </div>
    );
  }

  // Post-simulation debrief screen held for ~7.5s so the user can read the outcome message clearly
  if (isGeneratingVerdict) {
    const cityLabel = simState?.city_name || "";
    const countryLabel = simState?.country || "";
    const survived = simState?.status === "survived";
    const isBurnout = simState?.status === "game_over_burnout";
    const isPidgin = language === "pidgin";
    const outcomeBadge = survived
      ? isPidgin
        ? "MISSION COMPLETE • YOU SURVIVE MONTH 12"
        : "MISSION COMPLETE • MONTH 12 SURVIVED"
      : isBurnout
      ? isPidgin
        ? "BURNOUT REDLINE • STRESS HIT 100%"
        : "BURNOUT REDLINE • STRESS LIMIT REACHED"
      : isPidgin
      ? "RUNWAY EXHAUSTED • ACCOUNT DON EMPTY"
      : "RUNWAY EXHAUSTED • FUNDS DEPLETED";

    const badgeTone = survived
      ? "bg-signal-green-tint border-signal-green-border text-signal-green-bright"
      : isBurnout
      ? "bg-signal-amber-tint border-signal-amber-border text-signal-amber-text"
      : "bg-signal-red-tint border-signal-red-border text-signal-red-text";

    const auditSteps = isPidgin
      ? [
          { label: "Dey audit your 12-month cashflow ledger", threshold: 20 },
          { label: "Dey calculate biggest money drain & buffer", threshold: 55 },
          { label: "Dey print your final Black-Box Boarding Pass", threshold: 85 },
        ]
      : [
          { label: "Auditing monthly cashflow & recurring ledger", threshold: 20 },
          { label: "Calculating top expense drain & reserve buffer", threshold: 55 },
          { label: "Printing final Black-Box Boarding Pass", threshold: 85 },
        ];

    return (
      <div className="min-h-screen bg-cockpit flex flex-col items-center justify-center px-4 py-8">
        <div className="bg-cockpit-bay border border-cockpit-bezel shadow-bay rounded-3xl p-6 sm:p-8 max-w-lg w-full space-y-5">
          <div className="flex flex-col items-center text-center space-y-3">
            <div
              className={`w-14 h-14 rounded-2xl border flex items-center justify-center ${badgeTone}`}
            >
              {survived ? (
                <ShieldCheck className="w-7 h-7" />
              ) : (
                <ShieldAlert className="w-7 h-7" />
              )}
            </div>

            <span
              className={`inline-flex items-center gap-2 px-3 py-1 rounded-full border font-mono text-[11px] font-bold uppercase tracking-widest ${badgeTone}`}
            >
              {outcomeBadge}
            </span>

            <p className="font-mono text-xs uppercase tracking-widest text-telemetry-muted">
              {t.verdictPreparingStep}
            </p>
            <h2 className="font-display text-2xl sm:text-3xl font-bold text-telemetry-bright">
              {t.verdictGeneratingTitle}
            </h2>
            <p className="text-sm text-telemetry-muted leading-relaxed">
              {t.verdictGeneratingDesc(cityLabel, countryLabel)}
            </p>
          </div>

          {lastStepSummary && (
            <div className="rounded-xl bg-cockpit-elevated border border-cockpit-bezel px-4 py-3 text-left">
              <p className="font-mono text-[10px] uppercase tracking-widest text-telemetry-dim mb-1">
                {isPidgin ? "Final Turn Flight Log" : "Final Turn Log"}
              </p>
              <p className="text-xs sm:text-sm text-telemetry-bright leading-relaxed">
                {lastStepSummary}
              </p>
            </div>
          )}

          {/* 3-Step Black-Box Audit Progress */}
          <div className="space-y-2">
            {auditSteps.map((step) => {
              const done = verdictHoldProgress >= step.threshold;
              return (
                <div
                  key={step.label}
                  className={`flex items-center gap-2.5 rounded-xl px-3.5 py-2 border text-xs font-mono transition-colors ${
                    done
                      ? "bg-signal-green-tint border-signal-green-border text-signal-green-bright"
                      : "bg-cockpit border-cockpit-bezel text-telemetry-muted"
                  }`}
                >
                  {done ? (
                    <CheckCircle2 className="w-4 h-4 shrink-0" />
                  ) : (
                    <Loader2 className="w-4 h-4 shrink-0 animate-spin" />
                  )}
                  <span>{step.label}</span>
                </div>
              );
            })}
          </div>

          {/* Smooth progress bar + Continue immediately button once verdict is fetched */}
          <div className="space-y-3 pt-1">
            <div className="h-2 w-full rounded-full bg-cockpit overflow-hidden border border-cockpit-bezel">
              <div
                style={{ width: `${Math.max(6, verdictHoldProgress)}%` }}
                className="h-full bg-gradient-to-r from-[#008751] via-[#19C370] to-[#F59E0B] transition-[width] duration-150 ease-linear"
              />
            </div>

            {pendingVerdict && (
              <button
                type="button"
                onClick={() => {
                  playSound("click", soundEnabled);
                  finishVerdictTransition(pendingVerdict);
                }}
                className="w-full py-2.5 px-4 rounded-xl bg-signal-naija hover:bg-signal-green text-white font-display font-bold text-sm inline-flex items-center justify-center gap-2 transition-colors"
              >
                {isPidgin ? "Open Final Report Now" : "View Final Report Now"}
                <ArrowRight className="w-4 h-4" />
              </button>
            )}
          </div>
        </div>
      </div>
    );
  }

  // Dedicated Recovery Screen if Verdict API call fails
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
                {t.verdictErrorBadge}
              </p>
              <h2 className="font-display text-xl font-bold text-telemetry-bright mt-0.5">
                {t.verdictErrorTitle}
              </h2>
              <p className="text-sm text-telemetry-muted mt-1">
                {t.verdictErrorSummary(
                  simState.city_name,
                  simState.country,
                  monthsDone,
                  simState.currency_code
                )}
              </p>
              {errorMsg && (
                <p className="text-xs font-mono text-signal-amber-text mt-2">
                  {t.verdictFailedFallbackPrefix} {errorMsg}
                </p>
              )}
            </div>
          </div>

          <div className="bg-cockpit border border-cockpit-bezel rounded-xl p-4 grid grid-cols-3 gap-3 font-mono text-xs">
            <div>
              <p className="text-telemetry-muted uppercase">{t.finalStressLabelUpper}</p>
              <p
                className={`font-bold mt-1 ${
                  survived ? "text-signal-green-bright" : "text-signal-red-text"
                }`}
              >
                {simState.stress}%
              </p>
            </div>
            <div>
              <p className="text-telemetry-muted uppercase">{t.monthsSurvivedLabelUpper}</p>
              <p className="font-bold text-telemetry-bright mt-1">
                {monthsDone} / 12
              </p>
            </div>
            <div>
              <p className="text-telemetry-muted uppercase">{t.finalBalanceLabelUpper}</p>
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
              onClick={() => loadVerdictForState({ ...simState, language })}
              className="flex-1 py-3 px-4 rounded-xl bg-signal-naija hover:bg-signal-green text-white font-bold text-sm transition inline-flex items-center justify-center gap-2"
            >
              <RefreshCw className="w-4 h-4" />
              {t.verdictRetryButton}
            </button>
            <button
              type="button"
              onClick={handleReset}
              className="py-3 px-4 rounded-xl bg-cockpit-elevated hover:bg-cockpit-hover border border-cockpit-bezel text-telemetry-bright font-semibold text-sm transition inline-flex items-center justify-center gap-2"
            >
              <RotateCcw className="w-4 h-4" />
              {t.newSimulationButton}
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
        onLanguageChange={handleInRunLanguageChange}
      />
    );
  }

  if (phase === "playing" && simState) {
    return (
      <>
        {errorMsg && (
          <div className="max-w-7xl mx-auto px-4 pt-4">
            <div className="bg-signal-red-tint border border-signal-red-border text-signal-red-text rounded-xl px-4 py-3 text-sm font-medium flex items-center justify-between gap-3">
              <div className="flex items-center gap-2.5">
                <AlertCircle className="w-4 h-4 text-signal-red shrink-0" />
                <span>{errorMsg}</span>
              </div>
              <button
                type="button"
                onClick={() => setErrorMsg(null)}
                className="text-xs font-mono underline hover:opacity-80 shrink-0"
              >
                ×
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
          onLanguageChange={handleInRunLanguageChange}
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
      <FlightTakeoffOverlay
        flight={takeoffFlight}
        language={language}
        soundEnabled={soundEnabled}
        isReadyToLand={Boolean(pendingStartTurn)}
        onComplete={handleTakeoffComplete}
      />
      {/* Top Avionics Masthead */}
      <header className="bg-cockpit-bay/95 backdrop-blur-sm border-b border-cockpit-bezel sticky top-0 z-30">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 h-16 flex items-center justify-between gap-3">
          <div className="flex items-center gap-3 min-w-0">
            <div className="w-9 h-9 rounded-lg bg-signal-naija border border-signal-green-bright/40 flex items-center justify-center text-white shrink-0">
              <PlaneTakeoff className="w-4 h-4" />
            </div>
            <div className="flex items-center gap-2.5 min-w-0">
              <span className="font-display font-bold text-lg sm:text-xl tracking-tight text-telemetry-bright">
                JapaSim
              </span>
              <span className="hidden md:inline-flex items-center gap-1.5 font-mono text-[11px] uppercase tracking-wider px-2.5 py-0.5 rounded bg-cockpit-elevated border border-cockpit-bezel text-telemetry-muted">
                <span className="w-1.5 h-1.5 rounded-full bg-signal-green-bright" />
                {t.departureRoutePill}
              </span>
            </div>
          </div>

          <PreferencesControls />
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-4 sm:px-6 pt-7 sm:pt-9 space-y-8">
        {/* Mission Brief Hero with Cinematic Runway Backdrop (fixed dark photo scrim keeps text sharp in both themes) */}
        <section className="space-y-6">
          <div className="relative overflow-hidden rounded-2xl border border-cockpit-bezel bg-[#0B0F17] shadow-bay p-6 sm:p-9">
            <SafeImage
              src="/images/hero-runway-los.webp"
              alt={t.heroBadge}
              sizes="(max-width: 1280px) 100vw, 1280px"
              priority
              className="object-cover object-center opacity-55"
            />
            <div
              aria-hidden="true"
              className="absolute inset-0 bg-gradient-to-r from-[#0B0F17] via-[#0B0F17]/80 to-[#0B0F17]/30"
            />
            <div
              aria-hidden="true"
              className="absolute inset-0 bg-gradient-to-t from-[#0B0F17]/90 via-transparent to-[#0B0F17]/30"
            />

            <div className="relative z-10 max-w-2xl space-y-3">
              <div className="inline-flex items-center gap-2 font-mono text-[11px] uppercase tracking-widest px-2.5 py-1 rounded bg-[#0B0F17]/85 border border-[#17593B] text-[#19C370] font-semibold">
                <span className="w-1.5 h-1.5 rounded-full bg-[#19C370]" />
                {t.heroBadge}
              </div>
              <h1 className="font-display text-3xl sm:text-5xl font-bold tracking-tight text-white leading-[1.1]">
                {t.heroTitleStart}{" "}
                <span className="text-[#19C370]">{t.heroTitleAccent}</span>
              </h1>
              <p className="text-base sm:text-lg text-slate-200 leading-relaxed">
                {t.heroSubtitle}
              </p>
            </div>
          </div>

          {/* 3 Pre-Filed Flight Plans (1-Click Presets) */}
          <div className="space-y-2.5">
            <div className="flex items-center justify-between">
              <h2 className="font-mono text-xs uppercase tracking-widest text-telemetry-muted font-semibold">
                {t.presetsHeading}
              </h2>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-3 gap-3.5">
              {presets.map((preset, idx) => {
                const loc = localizePreset(preset, language);
                return (
                  <button
                    key={preset.id}
                    type="button"
                    onClick={() => {
                      playSound("click", soundEnabled);
                      handleLaunchPreset(preset);
                    }}
                    disabled={isStarting}
                    className="group text-left bg-cockpit-bay hover:bg-cockpit-elevated hover:-translate-y-0.5 active:scale-[0.985] border border-cockpit-bezel hover:border-signal-green rounded-xl p-4 sm:p-5 shadow-bay transition-all duration-150 flex flex-col justify-between disabled:opacity-50"
                  >
                    <div className="w-full">
                      <div className="flex items-center justify-between gap-2 mb-3">
                        <span className="font-mono text-[11px] font-semibold px-2.5 py-0.5 rounded bg-cockpit border border-cockpit-bezel text-telemetry-secondary">
                          0{idx + 1} · {loc.badge}
                        </span>
                        <span className="inline-flex items-center gap-1 font-mono text-xs font-bold text-signal-green-bright group-hover:translate-x-0.5 transition">
                          <ArrowRight className="w-3.5 h-3.5" />
                        </span>
                      </div>
                      <h3 className="font-display text-lg font-bold text-telemetry-bright group-hover:text-signal-green-bright transition">
                        {loc.title}
                      </h3>
                      <p className="text-sm text-telemetry-muted mt-1 leading-snug">
                        {loc.subtitle}
                      </p>
                    </div>
                  </button>
                );
              })}
            </div>
          </div>
        </section>

        {errorMsg && (
          <div
            role="alert"
            className="bg-signal-red-tint border border-signal-red-border text-signal-red-text rounded-xl px-4 py-3.5 text-sm font-medium flex items-center gap-3"
          >
            <AlertCircle className="w-5 h-5 text-signal-red shrink-0" />
            <span>{errorMsg}</span>
          </div>
        )}

        {/* Main Split Desk: Configurator (Left 7) + Ivory Boarding Pass (Right 5) */}
        <section className="grid grid-cols-1 lg:grid-cols-12 gap-7 items-start">
          {/* Left 7 Cols */}
          <div className="lg:col-span-7 bg-cockpit-bay border border-cockpit-bezel rounded-2xl shadow-bay divide-y divide-cockpit-bezel">
            {/* 01. Destination Corridor */}
            <div className="p-5 sm:p-7 space-y-4">
              <div className="flex flex-wrap items-baseline justify-between gap-2">
                <label
                  htmlFor="destination-search"
                  className="font-display text-lg font-bold text-telemetry-bright flex items-center gap-2"
                >
                  <span className="font-mono text-xs px-2 py-0.5 rounded bg-cockpit border border-cockpit-bezel text-signal-green-bright">
                    01
                  </span>
                  {t.featuredCorridorsTitle}
                </label>
                <span className="font-mono text-xs text-telemetry-muted">
                  {language === "pidgin"
                    ? `${featuredCities.length || 10} top hubs • Search ${totalVerifiedCountries} verified countries`
                    : `${featuredCities.length || 10} featured hubs • Search ${totalVerifiedCountries} verified countries`}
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
                    placeholder={
                      language === "pidgin"
                        ? `Search any of ${totalVerifiedCountries} countries (e.g. Japan, Portugal, Ghana, Qatar, Sweden...)`
                        : `Search ${totalVerifiedCountries} verified countries (e.g. Japan, Portugal, Ghana, Qatar, Sweden...)`
                    }
                    className="w-full bg-cockpit border border-cockpit-bezel focus:border-signal-green rounded-xl pl-10 pr-4 py-3 text-sm sm:text-base text-telemetry-bright placeholder:text-telemetry-dim outline-none transition"
                  />
                  {searchSuggestions.length > 0 && (
                    <div className="absolute left-0 right-0 top-full mt-1.5 z-30 rounded-xl bg-cockpit-bay border border-cockpit-bezel shadow-2xl overflow-hidden max-h-72 overflow-y-auto">
                      {searchSuggestions.map((item) => (
                        <button
                          key={item.id}
                          type="button"
                          onClick={() => {
                            playSound("click", soundEnabled);
                            const label = `${item.city_name}, ${item.country}`;
                            setCustomQuery(label);
                            void handleResolveCustom(label);
                          }}
                          className="w-full px-3.5 py-2.5 text-left hover:bg-cockpit-elevated flex items-center justify-between gap-3 border-b border-cockpit-bezel/50 last:border-b-0 transition-colors"
                        >
                          <span className="flex items-center gap-2.5 min-w-0">
                            <span className="text-lg leading-none">{item.flag_emoji}</span>
                            <span className="font-display font-semibold text-sm text-telemetry-bright truncate">
                              {item.city_name}
                            </span>
                            <span className="text-xs text-telemetry-muted truncate">
                              {item.country}
                            </span>
                          </span>
                          <span className="font-mono text-[11px] text-signal-green-bright shrink-0">
                            {item.airport_code} · {item.currency_code}
                          </span>
                        </button>
                      ))}
                    </div>
                  )}
                </div>
                <button
                  type="button"
                  onClick={() => handleResolveCustom()}
                  disabled={isResolvingCustom || !typedCustom}
                  className="px-4 py-3 rounded-xl bg-cockpit-elevated hover:bg-cockpit-hover border border-cockpit-bezel hover:border-signal-green text-telemetry-bright text-sm font-semibold transition disabled:opacity-40 shrink-0 inline-flex items-center justify-center gap-2"
                >
                  {isResolvingCustom ? (
                    <>
                      <Loader2 className="w-4 h-4 animate-spin text-signal-green-bright" />
                      {t.resolvingButton}
                    </>
                  ) : (
                    <>
                      <Radar className="w-4 h-4 text-signal-green-bright" />
                      {t.resolveButton}
                    </>
                  )}
                </button>
              </div>

              {/* Sample Global Coordinates */}
              <div className="flex flex-wrap items-center gap-1.5">
                <span className="font-mono text-xs text-telemetry-dim mr-1">
                  {t.customDestinationHeading}:
                </span>
                {SUPPORTED_COUNTRY_SAMPLES.map((place) => (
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

              {/* Custom Resolved Corridor Card */}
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
                    <div className="relative h-12 w-full bg-cockpit-elevated border-b border-cockpit-bezel/80 px-4 flex items-center justify-between overflow-hidden">
                      <svg
                        aria-hidden="true"
                        viewBox="0 0 400 48"
                        className="absolute inset-0 w-full h-full opacity-20 pointer-events-none"
                        preserveAspectRatio="none"
                      >
                        <path
                          d="M 10 42 Q 200 -8 390 42"
                          fill="none"
                          stroke="#10A35B"
                          strokeWidth="1.2"
                          strokeDasharray="4 4"
                        />
                        <circle cx="10" cy="42" r="2.5" fill="#10A35B" />
                        <circle cx="390" cy="42" r="2.5" fill="#F59E0B" />
                      </svg>
                      <span className="relative font-mono text-[11px] uppercase tracking-wider text-signal-amber font-semibold">
                        {t.estimateChip} · {customProfile.currency_code}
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
                          <span className="font-display font-bold text-base text-telemetry-bright block">
                            {customProfile.city_name}, {customProfile.country}
                          </span>
                          <p className="text-xs text-telemetry-muted mt-0.5">
                            {customProfile.visa_notes}
                          </p>
                        </div>
                      </div>
                      <div className="text-right font-mono text-xs">
                        <p className="font-bold text-signal-green-bright">
                          {t.fxBenchmarkValue(
                            customProfile.currency_code,
                            `₦${customProfile.fx_rate.toLocaleString()}`
                          )}
                        </p>
                        <p className="text-telemetry-muted mt-0.5">
                          {t.localMonthLabel}:{" "}
                          {formatCurrency(
                            customProfile.monthly_burn_local,
                            customProfile.currency_symbol,
                            false,
                            {
                              currencyCode: customProfile.currency_code,
                              destinationId: customProfile.id,
                            }
                          )}
                          {t.perMonthShort}
                        </p>
                      </div>
                    </div>
                  </button>
                )}

              {/* 8 Curated Corridor Tiles */}
              <div className="space-y-2 pt-1">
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
                          playSound("click", soundEnabled);
                          setSelectedCityId(city.id);
                          setCustomQuery("");
                        }}
                        className={`group text-left rounded-xl overflow-hidden border transition-all duration-150 hover:-translate-y-0.5 active:scale-[0.98] ${
                          selected
                            ? "bg-signal-green-tint border-signal-green ring-1 ring-signal-green/40"
                            : "bg-cockpit hover:bg-cockpit-elevated border-cockpit-bezel hover:border-telemetry-dim"
                        }`}
                      >
                        {/* City Landmark Photo Strip (fixed dark gradient scrim behind badge) */}
                        <div className="relative h-24 w-full bg-[#0B0F17] overflow-hidden">
                          <SafeImage
                            src={cityImg}
                            alt={`${city.city_name}, ${city.country}`}
                            sizes="(max-width: 640px) 50vw, 200px"
                            className="object-cover object-center group-hover:scale-105 transition-transform duration-300"
                          />
                          <div
                            aria-hidden="true"
                            className="absolute inset-0 bg-gradient-to-t from-[#0B0F17]/85 via-[#0B0F17]/25 to-[#0B0F17]/15"
                          />
                          <div className="absolute top-2 inset-x-2 flex items-center justify-between">
                            <span className="text-base drop-shadow">
                              {city.flag_emoji}
                            </span>
                            <span
                              className={`font-mono text-[10px] font-bold px-1.5 py-0.5 rounded backdrop-blur-sm ${
                                selected
                                  ? "bg-signal-naija text-white"
                                  : "bg-[#0B0F17]/85 text-white border border-white/20"
                              }`}
                            >
                              {city.airport_code}
                            </span>
                          </div>
                        </div>

                        {/* Solid High-Contrast Footer */}
                        <div className="p-2.5">
                          <p className="font-display font-bold text-sm text-telemetry-bright truncate">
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
                              {t.moSuffix}
                            </span>
                          </div>
                        </div>
                      </button>
                    );
                  })}
                </div>
              </div>
            </div>

            {/* 02. Pre-Departure Naira Savings */}
            <div className="p-5 sm:p-7 space-y-4">
              <div className="flex flex-wrap items-baseline justify-between gap-2">
                <label
                  htmlFor="naira-capital-input"
                  className="font-display text-lg font-bold text-telemetry-bright flex items-center gap-2"
                >
                  <span className="font-mono text-xs px-2 py-0.5 rounded bg-cockpit border border-cockpit-bezel text-signal-green-bright">
                    02
                  </span>
                  {t.capitalSectionTitle}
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
                aria-label={t.capitalInputAria}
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
                        onClick={() => {
                          playSound("click", soundEnabled);
                          setStartingNaira(stack.value);
                        }}
                        className={`px-3 py-2 rounded-lg font-mono text-xs font-bold border transition active:scale-95 ${
                          active
                            ? "bg-signal-naija text-white border-signal-green-bright"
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
                    aria-label={t.capitalInputAria}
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
                    className={`w-full bg-cockpit border rounded-xl pl-8 pr-3 py-2.5 font-mono text-sm font-bold text-telemetry-bright tabular-nums outline-none transition ${
                      nairaValidationError
                        ? "border-signal-red focus:border-signal-red"
                        : "border-cockpit-bezel focus:border-signal-green"
                    }`}
                  />
                </div>
              </div>

              {nairaValidationError && (
                <p
                  role="alert"
                  className="text-xs font-medium text-signal-red-text bg-signal-red-tint border border-signal-red-border rounded-lg px-3 py-2 flex items-center gap-2"
                >
                  <AlertCircle className="w-4 h-4 text-signal-red shrink-0" />
                  <span>{nairaValidationError}</span>
                </p>
              )}
            </div>

            {/* 03. Relocation Pathway */}
            <div
              role="group"
              aria-labelledby="pathway-group-heading"
              className="p-5 sm:p-7 space-y-4"
            >
              <h3
                id="pathway-group-heading"
                className="font-display text-lg font-bold text-telemetry-bright flex items-center gap-2"
              >
                <span className="font-mono text-xs px-2 py-0.5 rounded bg-cockpit border border-cockpit-bezel text-signal-green-bright">
                  03
                </span>
                {t.pathwaySectionTitle}
              </h3>

              <div className="grid grid-cols-1 sm:grid-cols-3 gap-3">
                {[
                  { id: "student" as PathwayType, icon: GraduationCap },
                  { id: "job_hunter" as PathwayType, icon: Compass },
                  { id: "relocating_with_job" as PathwayType, icon: Briefcase },
                ].map((item) => {
                  const Icon = item.icon;
                  const active = pathway === item.id;
                  const pText = t.pathways[item.id];
                  return (
                    <button
                      key={item.id}
                      type="button"
                      aria-pressed={active}
                      onClick={() => {
                        playSound("click", soundEnabled);
                        setPathway(item.id);
                      }}
                      className={`text-left rounded-xl p-4 border transition-all duration-150 hover:-translate-y-0.5 active:scale-[0.98] ${
                        active
                          ? "bg-signal-green-tint border-signal-green"
                          : "bg-cockpit hover:bg-cockpit-elevated border-cockpit-bezel"
                      }`}
                    >
                      <div
                        className={`w-8 h-8 rounded-lg flex items-center justify-center mb-2.5 ${
                          active
                            ? "bg-signal-naija text-white"
                            : "bg-cockpit-elevated text-telemetry-muted"
                        }`}
                      >
                        <Icon className="w-4 h-4" />
                      </div>
                      <p className="font-display font-bold text-sm sm:text-base text-telemetry-bright">
                        {pText.label}
                      </p>
                      <p className="text-xs text-telemetry-muted mt-1 leading-relaxed">
                        {pText.desc}
                      </p>
                    </button>
                  );
                })}
              </div>
            </div>
          </div>

          {/* Right 5 Cols: Physical Ivory Boarding Pass & Pre-Flight Manifest */}
          <div className="lg:col-span-5 lg:sticky lg:top-24 space-y-3">
            <div className="bg-ticket text-ticket-ink rounded-2xl overflow-hidden shadow-ticket border border-ticket-rule">
              {/* Dark Avionics Crown */}
              <div className="bg-ticket-ink text-white px-6 py-5">
                <div className="flex items-center justify-between font-mono text-[11px] uppercase tracking-widest text-slate-400 mb-3">
                  <span>{t.manifestHeaderTag}</span>
                  <span style={{ color: "#19C370" }}>
                    {isUnprofiledCustom
                      ? t.estimateChip
                      : activeProfile?.is_custom
                      ? t.estimateChip
                      : t.manifestSubheader}
                  </span>
                </div>

                <div className="flex items-center justify-between gap-3">
                  <div>
                    <p className="font-display text-3xl font-bold leading-none tracking-tight text-white">
                      LOS
                    </p>
                    <p className="font-mono text-xs text-slate-400 mt-1">
                      Lagos, NG
                    </p>
                  </div>

                  <div className="flex-1 flex items-center justify-center gap-2 px-2">
                    <div className="h-px flex-1 bg-slate-700" />
                    <Plane className="w-4 h-4 text-[#19C370] shrink-0" />
                    <div className="h-px flex-1 bg-slate-700" />
                  </div>

                  <div className="text-right">
                    <p className="font-display text-3xl font-bold leading-none tracking-tight text-[#19C370]">
                      {isUnprofiledCustom
                        ? "---"
                        : activeProfile
                        ? activeProfile.airport_code
                        : "---"}
                    </p>
                    <p className="font-mono text-xs text-slate-300 mt-1 truncate max-w-[150px]">
                      {isUnprofiledCustom
                        ? typedCustom
                        : activeProfile
                        ? `${activeProfile.flag_emoji} ${activeProfile.city_name}`
                        : "..."}
                    </p>
                  </div>
                </div>
              </div>

              {/* Die-Cut Ticket Perforation with Theme-Matching Notches */}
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
                          {typedCustom}
                        </p>
                        <p className="text-xs text-ticket-muted mt-1 leading-relaxed">
                          {t.visaFallbackNote}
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
                          {t.resolvingButton}
                        </>
                      ) : (
                        <>
                          <Radar className="w-3.5 h-3.5 text-[#19C370]" />
                          {t.resolveButton}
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
                          {t.day1FlightDeposit}
                        </span>
                        <span
                          className={
                            upfrontBitePercent >= 65
                              ? "text-red-700"
                              : "text-signal-naija"
                          }
                        >
                          {upfrontBitePercent}%
                        </span>
                      </div>

                      <div
                        role="progressbar"
                        aria-label={t.day1FlightDeposit}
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
                          ■ -
                          {formatCurrency(
                            activeProfile.upfront_cost_local,
                            activeProfile.currency_symbol,
                            false,
                            {
                              currencyCode: activeProfile.currency_code,
                              destinationId: activeProfile.id,
                            }
                          )}
                        </span>
                        <span className="text-signal-naija">
                          ■{" "}
                          {formatCurrency(
                            Math.max(0, previewOpeningBalance),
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

                    {/* Naira-First Conversion & Upfront Ledger */}
                    <div className="bg-ticket-surface border border-ticket-rule rounded-xl p-4 space-y-2 text-xs sm:text-sm">
                      <div className="flex justify-between items-baseline pb-2 border-b border-ticket-well">
                        <span className="text-ticket-muted font-medium">
                          {t.convertedLocalLabel(activeProfile.currency_code)} (1{" "}
                          {activeProfile.currency_code} = ₦
                          {activeProfile.fx_rate.toLocaleString()})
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
                            {t.landingLiquidBalanceLabel}
                          </span>
                          <span className="font-mono text-[11px] text-ticket-muted">
                            ≈{" "}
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
                          {t.estMonthlyCashflowTitle}
                        </span>
                        <span className="font-mono text-[11px] text-ticket-muted">
                          {t.incomeMonthlyLine(
                            formatCurrency(
                              estMonthlyIncome,
                              activeProfile.currency_symbol,
                              false,
                              {
                                currencyCode: activeProfile.currency_code,
                                destinationId: activeProfile.id,
                              }
                            )
                          )}{" "}
                          ·{" "}
                          {t.burnMonthlyLine(
                            formatCurrency(
                              activeProfile.monthly_burn_local,
                              activeProfile.currency_symbol,
                              false,
                              {
                                currencyCode: activeProfile.currency_code,
                                destinationId: activeProfile.id,
                              }
                            )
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
                        {t.moSuffix}
                      </span>
                    </div>

                    {previewOpeningBalance <= 0 && (
                      <div className="bg-red-50 border border-red-300 text-red-800 rounded-xl px-3.5 py-2.5 text-xs font-semibold flex items-start gap-2">
                        <ShieldAlert className="w-4 h-4 text-red-600 shrink-0 mt-0.5" />
                        <span>
                          {t.landingShortfallWarning(
                            formatNaira(
                              Math.abs(previewOpeningBalance) *
                                activeProfile.fx_rate
                            )
                          )}
                        </span>
                      </div>
                    )}
                  </>
                ) : (
                  <div className="py-6 text-center text-xs text-ticket-muted">
                    {t.capitalErrorRequired}
                  </div>
                )}

                {/* Launch Trigger */}
                <button
                  type="button"
                  onClick={() => handleStartSimulation()}
                  disabled={isStarting || Boolean(nairaValidationError)}
                  className="group relative overflow-hidden w-full py-4 px-5 rounded-xl bg-signal-naija hover:bg-signal-green hover:-translate-y-0.5 active:scale-[0.985] text-white font-display font-bold text-base sm:text-lg shadow-md hover:shadow-lg transition-all duration-150 flex items-center justify-center gap-2.5 disabled:opacity-45 disabled:cursor-not-allowed"
                >
                  <span
                    aria-hidden="true"
                    className="pointer-events-none absolute inset-0 -translate-x-full group-hover:translate-x-full transition-transform duration-700 bg-gradient-to-r from-transparent via-white/20 to-transparent"
                  />
                  {isStarting ? (
                    <>
                      <Loader2 className="w-5 h-5 animate-spin" />
                      {t.launchingButton(
                        activeProfile?.city_name || typedCustom || "..."
                      )}
                    </>
                  ) : (
                    <>
                      <PlaneTakeoff className="w-5 h-5" />
                      {t.launchButton}
                    </>
                  )}
                </button>
              </div>
            </div>

            {/* Data Provenance Disclaimer */}
            <p className="text-[11px] text-telemetry-dim flex items-start gap-1.5 px-1 leading-relaxed">
              <Info className="w-3.5 h-3.5 shrink-0 mt-0.5 text-telemetry-muted" />
              <span>{t.footerDisclaimer}</span>
            </p>
          </div>
        </section>
      </main>

      {/* Mobile Sticky Pre-Flight Dock (< lg) */}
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
            <p className="font-mono text-sm font-bold text-telemetry-bright truncate tabular-nums">
              {activeProfile && previewOpeningBalance !== null
                ? `${t.landingStepShort}: ${formatCurrency(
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
                {t.resolvingButton}
              </>
            ) : (
              <>
                {t.launchButton} <ArrowRight className="w-4 h-4" />
              </>
            )}
          </button>
        </div>
      </div>
    </div>
  );
}
