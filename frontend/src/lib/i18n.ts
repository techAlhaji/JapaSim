import type {
  ChoiceOption,
  LanguageType,
  MonthEventSummary,
  MonthSnapshot,
  PathwayType,
  ShockEvent,
} from "./types";
import { getLocalizedScenarioText } from "./scenarioTranslations";

export type ThemeMode = "dark" | "light";

export interface TranslationBundle {
  // Top Bar & Controls
  departureRoutePill: string;
  telemetryTag: string;
  flightActiveTag: string;
  monthProgressShort: (month: number) => string;
  langEnglish: string;
  langPidgin: string;
  themeDark: string;
  themeLight: string;
  themeToggleTitle: string;
  abortReset: string;
  abortResetShort: string;
  missionSummaryTag: string;
  reconfigureMission: string;

  // Landing Hero
  heroBadge: string;
  heroTitleStart: string;
  heroTitleAccent: string;
  heroSubtitle: string;

  // Presets & Featured Destinations
  presetsHeading: string;
  featuredCorridorsTitle: string;
  featuredCorridorsHint: string;
  customDestinationHeading: string;
  customDestinationPlaceholder: string;
  resolveButton: string;
  resolvingButton: string;
  estimateChip: string;
  perMonthShort: string;
  localMonthLabel: string;
  day1FlightDeposit: string;
  visaFallbackNote: string;

  // Custom Resolution Banners
  unresolvedWarning: (query: string) => string;
  customFallbackPrefix: string;
  customReadyTitle: (city: string, country: string, code: string) => string;
  customReadyDesc: (
    city: string,
    currency: string,
    fx: string,
    upfront: string,
    burn: string
  ) => string;

  // Capital & Pathway Setup
  capitalSectionTitle: string;
  capitalInputAria: string;
  minNairaHint: string;
  maxNairaHint: string;
  capitalErrorRequired: string;
  capitalErrorInvalid: string;
  capitalErrorLow: string;
  capitalErrorHigh: string;
  pathwaySectionTitle: string;
  pathways: Record<
    PathwayType,
    { label: string; tag: string; desc: string }
  >;

  // Language Section in Setup
  languageSectionTitle: string;
  englishDesc: string;
  pidginDesc: string;

  // Pre-Flight Boarding & Runway Manifest
  manifestHeaderTag: string;
  manifestSubheader: string;
  departureTicketLabel: string;
  startingCapitalLabel: string;
  convertedLocalLabel: (code: string) => string;
  fxBenchmarkTitle: string;
  fxBenchmarkValue: (code: string, rate: string) => string;
  day1DeductionsHeader: string;
  monthlySurvivalBurnHeader: (code: string) => string;
  landingLiquidBalanceLabel: string;
  landingShortfallWarning: (shortfallNaira: string) => string;
  estMonthlyCashflowTitle: string;
  estIncomeLabel: string;
  estBurnLabel: string;
  estMonthlyNetLabel: string;
  estPlusSurplus: string;
  estMinusBurn: string;
  runwayHintSurplus: string;
  runwayHintDeficit: string;
  launchButton: string;
  launchingButton: (city: string) => string;
  footerDisclaimer: string;
  loadingPresetsFallbackNote: string;

  // Error / Verdict Recovery States
  verdictErrorBadge: string;
  verdictErrorTitle: string;
  verdictErrorSummary: (city: string, country: string, month: number, code: string) => string;
  verdictGeneratingTitle: string;
  verdictGeneratingDesc: (city: string, country: string) => string;
  verdictPreparingStep: string;
  verdictFailedFallbackPrefix: string;
  verdictRetryButton: string;
  verdictRetryingButton: string;
  newSimulationButton: string;
  unableStartTitle: string;
  retryStartButton: string;

  // Dashboard HUD & Controls
  mobileTabDispatch: string;
  mobileTabTelemetry: string;
  liquidCashReserveLabel: string;
  burnoutStressLabel: string;
  monthlyCashflowLabel: string;
  stressLevels: {
    critical: string;
    strained: string;
    steady: string;
    calm: string;
  };
  escrowHeldLabel: (amount: string) => string;
  incomeMonthlyLine: (amount: string) => string;
  burnMonthlyLine: (amount: string) => string;
  netMonthlySurplusTag: string;
  netMonthlyDeficitTag: string;
  activeAdjustmentsTitle: string;
  remainingMonthsTag: (endMonth: number | null) => string;
  permanentTag: string;
  noRecurringAdjustments: string;
  showFixedReceipt: string;
  hideFixedReceipt: string;
  visaRealityPrefix: string;

  // 12-Month Flight Waypoints
  waypointsTitle: string;
  waypointsCompleted: (done: number) => string;
  waypointsShortSummary: (done: number) => string;
  monthLabel: (month: number) => string;
  landingStepShort: string;

  // Shock Card & Decisions
  monthIncomingTitle: (month: number, city: string) => string;
  eventCounterPill: (idx: number, total: number) => string;
  dispatchPendingLabel: string;
  chooseResponseLabel: string;
  keyboardHint: string;
  refundableEscrowBadge: string;
  impactCash: string;
  impactMonthlyPay: string;
  impactMonthlyBurn: string;
  impactStress: string;
  moSuffix: string;
  forNMonths: (n: number) => string;
  permanentSuffix: string;
  quietMonthBadge: string;
  quietMonthTitle: (month: number, city: string) => string;
  quietMonthBody: string;
  quietMonthSettledNote: string;
  quietMonthButton: (month: number) => string;
  applyingDecisionLabel: string;
  calculatingMonthEndLabel: string;

  // Chart & Flight Log
  chartTitle: string;
  chartBalanceLegend: (code: string) => string;
  chartStressLegend: string;
  chartMonthTooltip: (label: string) => string;
  chartZeroLineLabel: string;
  blackBoxTitle: string;
  blackBoxCount: (n: number) => string;
  blackBoxEmpty: string;
  blackBoxEventCount: (n: number) => string;
  blackBoxEscrowLabel: string;

  // Verdict & Boarding Pass
  outcomeBadgeSurvived: string;
  outcomeBadgeBurnout: string;
  outcomeBadgeBroke: string;
  routePassHeader: string;
  boardingPassTitle: string;
  monthsSurvivedValue: (done: number) => string;
  passengerRouteLabel: string;
  fromLagosSub: (flag: string, code: string) => string;
  pathwayLabelUpper: string;
  monthsSurvivedLabelUpper: string;
  finalStressLabelUpper: string;
  finalBalanceLabelUpper: string;
  recommendedBufferLabelUpper: string;
  noExtraBufferVal: string;
  reserveTargetMetSub: string;
  extraReserveSub: string;
  topDrainLabelUpper: string;
  escrowProtectedNote: (amt: string) => string;
  altitudeProfileTitle: string;
  altitudeProfileStart: string;
  altitudeProfileEnd: (m: number) => string;
  aiAssessmentTitle: string;
  survivalPlaybookTitle: string;
  downloadPngButton: string;
  renderingPngButton: string;
  shareOnXButton: string;
  runAnotherFlightButton: string;
  pngExportError: string;
  verdictCardFooterRoute: (city: string, country: string) => string;
  verdictCardFooterWatermark: string;

  // API Error Fallbacks
  apiTimeoutError: (sec: number) => string;
  apiUnreachableError: string;
  apiGenericError: (status: number) => string;
}

export const TRANSLATIONS: Record<LanguageType, TranslationBundle> = {
  english: {
    departureRoutePill: "LOS • Lagos → Abroad",
    telemetryTag: "JapaSim • Flight Deck",
    flightActiveTag: "Flight Active",
    monthProgressShort: (m) => `Month ${m} of 12`,
    langEnglish: "English",
    langPidgin: "Nigerian Pidgin",
    themeDark: "Dark",
    themeLight: "Light",
    themeToggleTitle: "Switch display theme",
    abortReset: "Abort & Reset",
    abortResetShort: "Abort",
    missionSummaryTag: "Post-Flight Black Box Summary",
    reconfigureMission: "New Relocation Plan",

    heroBadge: "Murtala Muhammed Int'l (LOS) → Global Corridor",
    heroTitleStart: "Can Your Naira Savings Survive",
    heroTitleAccent: "12 Months Abroad?",
    heroSubtitle:
      "Most calculators only show Day-1 flight and rent. Test how your Naira handles actual country laws, tax shocks, winter heating, FX swings, and black tax across all 12 months before buying a ticket.",

    presetsHeading: "1-Click Reality Scenarios",
    featuredCorridorsTitle: "Featured Relocation Hubs (8 Countries)",
    featuredCorridorsHint: "Live local currency economics",
    customDestinationHeading: "Quick-Select Supported Countries",
    customDestinationPlaceholder:
      "Search a supported city or country (e.g. UK, Canada, Germany, USA, UAE, Ireland, Australia, Rwanda)...",
    resolveButton: "Check Country",
    resolvingButton: "Loading...",
    estimateChip: "Estimate",
    perMonthShort: "/mo",
    localMonthLabel: "Est. monthly burn",
    day1FlightDeposit: "Day-1 arrival costs",
    visaFallbackNote:
      "Estimated corridor assumptions active - verify official immigration fees before applying.",

    unresolvedWarning: (query) =>
      `Unable to resolve "${query}". Check spelling or pick one of our 8 featured cities.`,
    customFallbackPrefix: "Offline baseline active:",
    customReadyTitle: (city, country, code) =>
      `Flight plan loaded: ${city}, ${country} (${code})`,
    customReadyDesc: (city, currency, fx, upfront, burn) =>
      `Custom benchmark for ${city}: ${fx} per 1 ${currency} • Day-1 arrival ${upfront} • Monthly living ${burn}.`,

    capitalSectionTitle: "Your Starting Relocation Capital (NGN)",
    capitalInputAria: "Starting relocation savings in Naira",
    minNairaHint: "₦1M min",
    maxNairaHint: "₦80M max",
    capitalErrorRequired: "Enter your starting savings in Nigerian Naira.",
    capitalErrorInvalid: "Please enter a valid positive number.",
    capitalErrorLow: "Minimum starting capital is ₦1,000,000 for Day-1 survival.",
    capitalErrorHigh: "Maximum simulated savings cap is ₦500,000,000.",
    pathwaySectionTitle: "Select Relocation Pathway",
    pathways: {
      student: {
        label: "Study Visa",
        tag: "20-Hr Work Cap",
        desc: "Part-time legal campus/term shift earnings alongside coursework pressure.",
      },
      job_hunter: {
        label: "Job Hunter / Dependent",
        tag: "Gig Survival",
        desc: "Hustling temp shifts & networking while fighting local experience barriers.",
      },
      relocating_with_job: {
        label: "Sponsored Skilled Job",
        tag: "Full Payroll",
        desc: "Salaried offer from Day 1, hit early by PAYE taxes, probation & higher expectations.",
      },
    },

    languageSectionTitle: "Simulation Language",
    englishDesc: "Clean standard English across briefings & events",
    pidginDesc: "Authentic Lagos/diaspora Pidgin storytelling",

    manifestHeaderTag: "Pre-Flight Manifest",
    manifestSubheader: "Runway & Landing Readiness",
    departureTicketLabel: "Departure",
    startingCapitalLabel: "Total Bankroll",
    convertedLocalLabel: (code) => `Converted (${code})`,
    fxBenchmarkTitle: "Simulated FX Benchmark",
    fxBenchmarkValue: (code, rate) => `1 ${code} = ${rate}`,
    day1DeductionsHeader: "Day-1 Landing Deductions (Flight + Deposit)",
    monthlySurvivalBurnHeader: (code) => `Estimated Monthly Burn (${code})`,
    landingLiquidBalanceLabel: "Liquid Balance on Landing",
    landingShortfallWarning: (shortfall) =>
      `Critical warning: Your Naira savings will go broke on Day 1 by ${shortfall}. Add more capital before launching.`,
    estMonthlyCashflowTitle: "Projected Monthly Cashflow",
    estIncomeLabel: "Baseline Monthly Net Pay",
    estBurnLabel: "Baseline Monthly Burn",
    estMonthlyNetLabel: "Net Monthly Runway",
    estPlusSurplus: "Surplus",
    estMinusBurn: "Burn",
    runwayHintSurplus:
      "Baseline income exceeds fixed living costs - watch for sudden financial shocks & tax holds.",
    runwayHintDeficit:
      "Monthly fixed costs exceed baseline earnings - your landing cushion must bridge the gap.",
    launchButton: "Launch 12-Month Simulation",
    launchingButton: (city) => `Departing LOS → ${city}...`,
    footerDisclaimer:
      "JapaSim models illustrative currency assumptions and country-specific scenarios - always verify live exchange rates, statutory fees, and visa guidance officially.",
    loadingPresetsFallbackNote: "Loaded offline corridor profiles cleanly.",

    verdictErrorBadge: "Transmission Error",
    verdictErrorTitle: "Unable to Generate Final Black-Box Verdict",
    verdictErrorSummary: (city, country, month, code) =>
      `Your 12-month telemetry in ${city}, ${country} finished at Month ${month} (${code} balance saved cleanly). Click below to retry the post-flight verdict summary.`,
    verdictGeneratingTitle: "Compiling Your Black-Box Verdict",
    verdictGeneratingDesc: (city, country) =>
      `Reviewing 12 months of ledger cashflow, stress spikes, and choices in ${city}, ${country}...`,
    verdictPreparingStep: "Computing 3-month safe reserve target...",
    verdictFailedFallbackPrefix: "Verdict endpoint failed:",
    verdictRetryButton: "Retry Verdict Summary",
    verdictRetryingButton: "Generating Verdict...",
    newSimulationButton: "Start New Flight",
    unableStartTitle: "Unable to Start Simulation",
    retryStartButton: "Retry Launch",

    mobileTabDispatch: "Active Event",
    mobileTabTelemetry: "Cockpit & Log",
    liquidCashReserveLabel: "Liquid Cash Reserve",
    burnoutStressLabel: "Stress & Burnout Meter",
    monthlyCashflowLabel: "Monthly Baseline Cashflow",
    stressLevels: {
      critical: "Redline Risk",
      strained: "Strained",
      steady: "Manageable",
      calm: "Calm",
    },
    escrowHeldLabel: (amt) => `${amt} held in refundable housing/utility deposit escrow`,
    incomeMonthlyLine: (amt) => `In: ${amt}/mo`,
    burnMonthlyLine: (amt) => `Out: ${amt}/mo`,
    netMonthlySurplusTag: "Monthly Surplus",
    netMonthlyDeficitTag: "Monthly Burn Gap",
    activeAdjustmentsTitle: "Active Recurring Cashflow Adjustments",
    remainingMonthsTag: (endM) => (endM ? `Until M${endM}` : "Ongoing"),
    permanentTag: "Permanent",
    noRecurringAdjustments: "No extra recurring commitments active yet.",
    showFixedReceipt: "Inspect fixed living costs",
    hideFixedReceipt: "Hide fixed living costs",
    visaRealityPrefix: "Corridor reality:",

    waypointsTitle: "12-Month Flight Waypoints",
    waypointsCompleted: (done) => `${done}/12 Months Logged`,
    waypointsShortSummary: (done) => `${done}/12 Logged`,
    monthLabel: (m) => `Month ${m}`,
    landingStepShort: "Landed",

    monthIncomingTitle: (m, city) => `Month ${m} Decision • ${city}`,
    eventCounterPill: (i, total) => `Event ${i} of ${total}`,
    dispatchPendingLabel: "Pending Action",
    chooseResponseLabel: "Choose Your Survival Response (Keys A / B / C)",
    keyboardHint: "Tip: Press A, B, or C to decide quickly",
    refundableEscrowBadge: "Refundable Escrow",
    impactCash: "Immediate Cash",
    impactMonthlyPay: "Monthly Pay",
    impactMonthlyBurn: "Monthly Burn",
    impactStress: "Stress",
    moSuffix: "/mo",
    forNMonths: (n) => `(${n} mo)`,
    permanentSuffix: "(permanent)",
    quietMonthBadge: "Calm Skies • No Major Shock",
    quietMonthTitle: (m, city) => `Month ${m} Quiet Stretch in ${city}`,
    quietMonthBody:
      "Routine living expenses, bills, and any active recurring income/deductions settle smoothly this month with zero surprise emergencies.",
    quietMonthSettledNote: "Fixed monthly income & expenses will settle on continue.",
    quietMonthButton: (m) => `Complete Month ${m} & Continue`,
    applyingDecisionLabel: "Applying choice & updating telemetry...",
    calculatingMonthEndLabel: "Settling month-end balance & scheduling next events...",

    chartTitle: "12-Month Bank Balance & Stress Trajectory",
    chartBalanceLegend: (code) => `Balance (${code})`,
    chartStressLegend: "Stress %",
    chartMonthTooltip: (label) => (label === "Landing" ? "Day-1 Arrival" : label),
    chartZeroLineLabel: "ZERO RUNWAY",
    blackBoxTitle: "Black-Box Flight Log",
    blackBoxCount: (n) => `${n} Logged Entries`,
    blackBoxEmpty: "Your Day-1 arrival and monthly decisions will log here.",
    blackBoxEventCount: (n) => `${n} events resolved`,
    blackBoxEscrowLabel: "Escrow Deposit",

    outcomeBadgeSurvived: "SURVIVED YEAR 1 • CLEARED FOR YEAR 2",
    outcomeBadgeBurnout: "BURNOUT TERMINAL • 100% STRESS REACHED",
    outcomeBadgeBroke: "INSOLVENT • BANK BALANCE HIT ZERO",
    routePassHeader: "JAPASIM • POST-FLIGHT BOARDING VERDICT",
    boardingPassTitle: "Relocation Black-Box Verdict",
    monthsSurvivedValue: (done) => `${done} / 12 Months`,
    passengerRouteLabel: "CORRIDOR",
    fromLagosSub: (flag, code) => `LOS Lagos → ${flag} ${code}`,
    pathwayLabelUpper: "PATHWAY",
    monthsSurvivedLabelUpper: "MONTHS COMPLETED",
    finalStressLabelUpper: "FINAL STRESS",
    finalBalanceLabelUpper: "CLOSING LIQUID RESERVE",
    recommendedBufferLabelUpper: "EXTRA NAIRA BUFFER NEEDED",
    noExtraBufferVal: "₦0 (Target Met)",
    reserveTargetMetSub: "Meets 3-month emergency reserve target",
    extraReserveSub: "Recommended before boarding LOS departure",
    topDrainLabelUpper: "LARGEST EXPENSE BUCKET",
    escrowProtectedNote: (amt) =>
      `Includes ${amt} held in refundable tenancy/utility deposit escrow (excluded from permanent shock loss).`,
    altitudeProfileTitle: "12-Month Balance Profile",
    altitudeProfileStart: "Day 1",
    altitudeProfileEnd: (m) => `Month ${m}`,
    aiAssessmentTitle: "Post-Flight Financial Analysis",
    survivalPlaybookTitle: "Country-Specific Year-1 Survival Playbook",
    downloadPngButton: "Download Verdict Boarding Pass (PNG)",
    renderingPngButton: "Rendering Boarding Pass...",
    shareOnXButton: "Share Result on X",
    runAnotherFlightButton: "Simulate Another City / Capital",
    pngExportError:
      "Unable to generate PNG image in this browser session. Please try again or take a screenshot.",
    verdictCardFooterRoute: (city, country) =>
      `JapaSim Survival Telemetry • ${city}, ${country}`,
    verdictCardFooterWatermark: "VERIFY OFFICIAL FEES BEFORE RELOCATING",

    apiTimeoutError: (sec) =>
      `Request timed out after ${sec}s. Please try again.`,
    apiUnreachableError:
      "Unable to reach JapaSim backend server. Make sure the API is running and check your network.",
    apiGenericError: (status) => `Server returned an error (${status}).`,
  },

  pidgin: {
    departureRoutePill: "LOS • Lagos → Abroad",
    telemetryTag: "JapaSim • Flight Cockpit",
    flightActiveTag: "Flight Dey Move",
    monthProgressShort: (m) => `Month ${m} inside 12`,
    langEnglish: "English",
    langPidgin: "Nigerian Pidgin",
    themeDark: "Dark",
    themeLight: "Light",
    themeToggleTitle: "Change light or dark mode",
    abortReset: "Cancel & Restart",
    abortResetShort: "Restart",
    missionSummaryTag: "After-Flight Black Box Report",
    reconfigureMission: "Plan New Japa Trip",

    heroBadge: "Murtala Muhammed Int'l (LOS) → Any Country",
    heroTitleStart: "Your Naira Savings Fit Carry You Survive",
    heroTitleAccent: "12 Months Abroad?",
    heroSubtitle:
      "Plenty calculators only count ticket and first rent. Test how your Naira go handle real country laws, emergency tax cut, winter heater bills, FX wahala, and Naija billing for 12 full months before you cut ticket.",

    presetsHeading: "1-Click Sharp Test Routes",
    featuredCorridorsTitle: "Top Japa Cities (8 Countries)",
    featuredCorridorsHint: "Real local currency math",
    customDestinationHeading: "Supported Countries Inside Our DB",
    customDestinationPlaceholder:
      "Search city or country inside DB (e.g. UK, Canada, Germany, USA, UAE, Ireland, Australia, Rwanda)...",
    resolveButton: "Check Country",
    resolvingButton: "Dey Check...",
    estimateChip: "Estimate",
    perMonthShort: "/mo",
    localMonthLabel: "Monthly expenses",
    day1FlightDeposit: "Day-1 landing money",
    visaFallbackNote:
      "Estimated country numbers active - confirm official visa fees before you apply.",

    unresolvedWarning: (query) =>
      `We no fit lock "${query}" cleanly. Check spelling or pick inside our 8 main cities.`,
    customFallbackPrefix: "Offline baseline active:",
    customReadyTitle: (city, country, code) =>
      `City plan ready: ${city}, ${country} (${code})`,
    customReadyDesc: (city, currency, fx, upfront, burn) =>
      `Estimated profile for ${city}: ${fx} = 1 ${currency} • Day-1 landing ${upfront} • Monthly living ${burn}.`,

    capitalSectionTitle: "How Much Naira You Hold Dey Travel (NGN)",
    capitalInputAria: "Starting Naira savings amount",
    minNairaHint: "₦1M lowest",
    maxNairaHint: "₦80M highest",
    capitalErrorRequired: "Abeg enter how much Naira you hold before flying.",
    capitalErrorInvalid: "Abeg type valid positive number.",
    capitalErrorLow: "Minimum Naira to start trip na ₦1,000,000.",
    capitalErrorHigh: "Highest Naira capital wey simulator take na ₦500,000,000.",
    pathwaySectionTitle: "Pick Your Relocation Route",
    pathways: {
      student: {
        label: "Study Visa (Student)",
        tag: "20-Hr Work Cap",
        desc: "Part-time legal school/term shift money mixed with lectures and assignments.",
      },
      job_hunter: {
        label: "Job Hunter / Dependent",
        tag: "Temp Hustle",
        desc: "Doing survival shifts & networking while fighting local work experience wall.",
      },
      relocating_with_job: {
        label: "Direct Job Sponsor",
        tag: "Full Salary",
        desc: "Monthly paycheck from Day 1, though PAYE tax, probation & billing go show early.",
      },
    },

    languageSectionTitle: "Pick Language",
    englishDesc: "Clean standard English everywhere",
    pidginDesc: "Natural Naija Pidgin street & diaspora vibe",

    manifestHeaderTag: "Pre-Flight Check",
    manifestSubheader: "Runway & Landing Balance",
    departureTicketLabel: "Take-Off",
    startingCapitalLabel: "Total Cash",
    convertedLocalLabel: (code) => `Changed to (${code})`,
    fxBenchmarkTitle: "Simulated FX Rate",
    fxBenchmarkValue: (code, rate) => `1 ${code} = ${rate}`,
    day1DeductionsHeader: "Day-1 Costs (Ticket + Rent Deposit)",
    monthlySurvivalBurnHeader: (code) => `Monthly Living Expenses (${code})`,
    landingLiquidBalanceLabel: "Cash Remaining When You Land",
    landingShortfallWarning: (shortfall) =>
      `Danger alert: Your Naira no go reach settle Day-1 ticket and deposit - shortfall na ${shortfall}. Add more money first!`,
    estMonthlyCashflowTitle: "Expected Monthly Cash Balance",
    estIncomeLabel: "Monthly Net Income",
    estBurnLabel: "Monthly Fixed Expenses",
    estMonthlyNetLabel: "Monthly Cash Movement",
    estPlusSurplus: "Gain",
    estMinusBurn: "Chop",
    runwayHintSurplus:
      "Monthly pay pass normal expenses - just watch out for emergency shocks and tax holds.",
    runwayHintDeficit:
      "Monthly bills pass steady income - cash wey remain after landing go cover the gap.",
    launchButton: "Start 12-Month Survival Run",
    launchingButton: (city) => `Plane dey fly LOS → ${city}...`,
    footerDisclaimer:
      "JapaSim show realistic estimates and country scenarios - always confirm live FX rates, government fees, and visa rules officially.",
    loadingPresetsFallbackNote: "Offline city data loaded cleanly.",

    verdictErrorBadge: "Network Hiccup",
    verdictErrorTitle: "Verdict Summary No Fit Load Right Now",
    verdictErrorSummary: (city, country, month, code) =>
      `Your 12-month journey for ${city}, ${country} reach Month ${month} (final ${code} balance save cleanly). Click below try pull your post-flight verdict again.`,
    verdictGeneratingTitle: "Dey Arrange Your Final Black-Box Verdict",
    verdictGeneratingDesc: (city, country) =>
      `Dey check 12 months of money movement, stress spikes, and every choice for ${city}, ${country}...`,
    verdictPreparingStep: "Dey calculate 3-month emergency buffer target...",
    verdictFailedFallbackPrefix: "Verdict call fail:",
    verdictRetryButton: "Try Pull Verdict Again",
    verdictRetryingButton: "Dey Compile Verdict...",
    newSimulationButton: "Start Fresh Trip",
    unableStartTitle: "Simulation No Fit Start",
    retryStartButton: "Try Launch Again",

    mobileTabDispatch: "Current Event",
    mobileTabTelemetry: "Account & Log",
    liquidCashReserveLabel: "Cash Wey Dey Account",
    burnoutStressLabel: "Stress & Burnout Meter",
    monthlyCashflowLabel: "Monthly Steady Cashflow",
    stressLevels: {
      critical: "Danger Redline",
      strained: "Body Dey Tight",
      steady: "Dey Manageable",
      calm: "Head Dey Cool",
    },
    escrowHeldLabel: (amt) => `${amt} lock inside refundable house/utility deposit escrow`,
    incomeMonthlyLine: (amt) => `Enter: ${amt}/mo`,
    burnMonthlyLine: (amt) => `Commot: ${amt}/mo`,
    netMonthlySurplusTag: "Monthly Surplus",
    netMonthlyDeficitTag: "Monthly Burn Gap",
    activeAdjustmentsTitle: "Active Monthly Income/Expense Changes",
    remainingMonthsTag: (endM) => (endM ? `Till M${endM}` : "Ongoing"),
    permanentTag: "Permanent",
    noRecurringAdjustments: "No extra monthly commitment dey active yet.",
    showFixedReceipt: "Check monthly bills breakdown",
    hideFixedReceipt: "Hide monthly bills breakdown",
    visaRealityPrefix: "Country truth:",

    waypointsTitle: "12-Month Flight Waypoints",
    waypointsCompleted: (done) => `${done}/12 Months Complete`,
    waypointsShortSummary: (done) => `${done}/12 Done`,
    monthLabel: (m) => `Month ${m}`,
    landingStepShort: "Landed",

    monthIncomingTitle: (m, city) => `Month ${m} Decision • ${city}`,
    eventCounterPill: (i, total) => `Matter ${i} of ${total}`,
    dispatchPendingLabel: "Need Choice",
    chooseResponseLabel: "Pick Wetin You Go Do (Press A / B / C)",
    keyboardHint: "Sharp tip: Press A, B, or C key to pick fast",
    refundableEscrowBadge: "Refundable Deposit",
    impactCash: "Sharp Cash",
    impactMonthlyPay: "Monthly Pay",
    impactMonthlyBurn: "Monthly Bills",
    impactStress: "Stress",
    moSuffix: "/mo",
    forNMonths: (n) => `(${n} mo)`,
    permanentSuffix: "(permanent)",
    quietMonthBadge: "Smooth Month • No Shock Show",
    quietMonthTitle: (m, city) => `Month ${m} Calm Stretch Inside ${city}`,
    quietMonthBody:
      "Normal monthly rent, food, bills, and active recurring pay/charges go settle cleanly this month without surprise wahala.",
    quietMonthSettledNote: "Normal monthly pay & bills go balance once you press continue.",
    quietMonthButton: (m) => `Finish Month ${m} & Move Forward`,
    applyingDecisionLabel: "Dey lock choice & update balance...",
    calculatingMonthEndLabel: "Dey settle month-end account & line next month events...",

    chartTitle: "12-Month Bank Balance & Stress Movement",
    chartBalanceLegend: (code) => `Balance (${code})`,
    chartStressLegend: "Stress %",
    chartMonthTooltip: (label) => (label === "Landing" ? "Day-1 Landing" : label),
    chartZeroLineLabel: "SAPA ZERO LINE",
    blackBoxTitle: "Black-Box Flight Record",
    blackBoxCount: (n) => `${n} Entries Saved`,
    blackBoxEmpty: "Your Day-1 landing and monthly moves go show here.",
    blackBoxEventCount: (n) => `${n} matters settled`,
    blackBoxEscrowLabel: "Refundable Deposit",

    outcomeBadgeSurvived: "YOU SURVIVE YEAR 1 • READY FOR YEAR 2",
    outcomeBadgeBurnout: "BURNOUT HIT • STRESS TOUCH 100%",
    outcomeBadgeBroke: "SAPA HIT • ACCOUNT BALANCE TOUCH ZERO",
    routePassHeader: "JAPASIM • AFTER-FLIGHT BOARDING VERDICT",
    boardingPassTitle: "Relocation Black-Box Verdict",
    monthsSurvivedValue: (done) => `${done} / 12 Months`,
    passengerRouteLabel: "CORRIDOR",
    fromLagosSub: (flag, code) => `LOS Lagos → ${flag} ${code}`,
    pathwayLabelUpper: "ROUTE",
    monthsSurvivedLabelUpper: "MONTHS COMPLETED",
    finalStressLabelUpper: "FINAL STRESS",
    finalBalanceLabelUpper: "CLOSING CASH RESERVE",
    recommendedBufferLabelUpper: "EXTRA NAIRA BUFFER NEEDED",
    noExtraBufferVal: "₦0 (Target Complete)",
    reserveTargetMetSub: "You clear 3-month emergency cushion target",
    extraReserveSub: "Hold extra cash before boarding LOS plane",
    topDrainLabelUpper: "BIGGEST MONEY CHOPPER",
    escrowProtectedNote: (amt) =>
      `Inside this run, ${amt} lock safely as refundable deposit escrow (no be permanent loss).`,
    altitudeProfileTitle: "12-Month Balance Shape",
    altitudeProfileStart: "Day 1",
    altitudeProfileEnd: (m) => `Month ${m}`,
    aiAssessmentTitle: "After-Flight Money Breakdown",
    survivalPlaybookTitle: "Country-Specific Year-1 Survival Tips",
    downloadPngButton: "Download Boarding Pass Verdict (PNG)",
    renderingPngButton: "Dey Prepare PNG Card...",
    shareOnXButton: "Post Result for X",
    runAnotherFlightButton: "Test Another City or Capital",
    pngExportError:
      "Browser no fit save PNG image right now. Try again or screenshot the card.",
    verdictCardFooterRoute: (city, country) =>
      `JapaSim Survival Telemetry • ${city}, ${country}`,
    verdictCardFooterWatermark: "CONFIRM OFFICIAL FEES BEFORE YOU TRAVEL",

    apiTimeoutError: (sec) =>
      `Server take pass ${sec}s reply. Abeg try again.`,
    apiUnreachableError:
      "No fit reach JapaSim backend server. Check your internet or confirm say backend dey run.",
    apiGenericError: (status) => `Server drop error (${status}).`,
  },
};

const PRESET_PIDGIN: Record<string, { badge: string; title: string; subtitle: string }> = {
  preset_manchester_student: {
    badge: "🇬🇧 UK Study Visa",
    title: "Student for Manchester - ₦18M",
    subtitle: "20-hr weekly cap vs. winter heater & rent bill",
  },
  preset_toronto_hunter: {
    badge: "🇨🇦 Express Entry / OWP",
    title: "Job Hunter for Toronto - ₦25M",
    subtitle: "C$2,040/mo expenses vs. 'Canadian Experience' wall",
  },
  preset_berlin_worker: {
    badge: "🇩🇪 EU Blue Card",
    title: "Skilled Worker for Berlin - ₦14M",
    subtitle: "3-month Kaution crunch + Tax Class VI + Pidgin",
  },
};

export function localizePreset(
  preset: { id: string; badge: string; title: string; subtitle: string },
  lang: LanguageType
): { badge: string; title: string; subtitle: string } {
  if (lang !== "pidgin") return preset;
  return PRESET_PIDGIN[preset.id] ?? preset;
}

const CATEGORY_PIDGIN_MAP: Record<string, string> = {
  "Housing & Bills": "House & Light/Water Bills",
  "Visa & Bureaucracy": "Visa & Paperwork",
  "Work & Hustle": "Work & Hustle",
  "Social & Survival": "Life & Diaspora Matter",
  "Weather & Health": "Weather & Hospital",
  "FX & Black Tax": "FX & Home Billing",
};

export function localizeCategoryLabel(category: string, lang: LanguageType): string {
  if (lang !== "pidgin") return category;
  return CATEGORY_PIDGIN_MAP[category] ?? category;
}

const SEVERITY_LABELS: Record<LanguageType, Record<string, string>> = {
  english: { moderate: "Moderate", high: "High Alert", critical: "Critical" },
  pidgin: { moderate: "Manageable", high: "Serious Matter", critical: "Red Alert" },
};

export function localizeSeverityLabel(severity: string, lang: LanguageType): string {
  return SEVERITY_LABELS[lang]?.[severity] ?? severity;
}

const DRAIN_LABEL_PIDGIN: Record<string, string> = {
  "Upfront Flight & Deposit": "Day-1 Flight & House Deposit",
  "Rent & Housing": "Monthly Rent & Housing",
  "Utilities, Food & Transit": "Light, Food & Transport",
  "Recurring Commitments": "Recurring Monthly Commitments",
};

export function localizeDrainLabel(label: string, lang: LanguageType): string {
  if (lang !== "pidgin") return label;
  if (DRAIN_LABEL_PIDGIN[label]) return DRAIN_LABEL_PIDGIN[label];
  if (label.startsWith("Shocks: ")) {
    const rawCat = label.slice("Shocks: ".length);
    return `Shocks: ${localizeCategoryLabel(rawCat, lang)}`;
  }
  return label;
}

export function localizeShockEvent(event: ShockEvent, lang: LanguageType): ShockEvent {
  const tr = getLocalizedScenarioText(event.event_id, lang);
  if (!tr) return event;
  const authList =
    event.source_authorities && event.source_authorities.length > 0
      ? Array.from(new Set(event.source_authorities)).sort().join(", ")
      : "";
  const localizedBrain =
    lang === "pidgin"
      ? `Real Country Matter • ${localizeCategoryLabel(event.category, "pidgin")}${
          authList ? ` • Ref: ${authList}` : ""
        }`
      : `Country Realism • ${event.category}${
          authList ? ` • Ref: ${authList}` : ""
        }`;
  return {
    ...event,
    title: tr.title,
    narrative: tr.description,
    agent_brain_context: localizedBrain,
    choices: event.choices.map((ch: ChoiceOption) => {
      const cTr = tr.choices[ch.id];
      if (!cTr) return ch;
      const hadEst =
        ch.description.endsWith(" (estimated impact)") ||
        ch.description.endsWith(" (rough estimate)");
      const suffix =
        hadEst && (ch.cost_delta !== 0 || ch.recurring_expense_delta !== 0 || ch.recurring_income_delta !== 0)
          ? lang === "pidgin"
            ? " (rough estimate)"
            : " (estimated impact)"
          : "";
      return {
        ...ch,
        label: cTr.label,
        description: `${cTr.summary}${suffix}`,
        outcome_note: `${cTr.label}: ${cTr.summary}`,
      };
    }),
  };
}

export function localizeMonthEventSummary(
  ev: MonthEventSummary,
  lang: LanguageType
): MonthEventSummary {
  const tr = getLocalizedScenarioText(ev.event_id, lang);
  if (!tr) return ev;
  const colonIdx = ev.choice_label.indexOf(": ");
  const cid = colonIdx > 0 ? ev.choice_label.slice(0, colonIdx) : "";
  const cTr = tr.choices[cid];
  return {
    ...ev,
    event_title: tr.title,
    choice_label: cTr ? `${cid}: ${cTr.label}` : ev.choice_label,
  };
}

export function localizeSnapshot(
  snap: MonthSnapshot,
  lang: LanguageType
): MonthSnapshot {
  if (snap.month === 0) {
    return {
      ...snap,
      label: lang === "pidgin" ? "Day-1 Land" : "Landing",
      event_title:
        lang === "pidgin"
          ? snap.event_title.replace("Landed in ", "Don Land ").replace("(Flight + Deposit Deducted)", "(Flight + Deposit Commot)")
          : snap.event_title.replace("Don Land ", "Landed in ").replace("(Flight + Deposit Commot)", "(Flight + Deposit Deducted)"),
    };
  }
  if (snap.event_title.startsWith("Quiet Month")) {
    return {
      ...snap,
      event_title: lang === "pidgin" ? "Quiet Month - Normal Living" : "Quiet Month - Routine Living",
      choice_label: lang === "pidgin" ? "Normal Budget" : "Routine Budget",
    };
  }
  const localizedEvents = (snap.events ?? []).map((e) => localizeMonthEventSummary(e, lang));
  if (localizedEvents.length > 0) {
    const lastEv = localizedEvents[localizedEvents.length - 1];
    const joinedTitle =
      localizedEvents.length > 1
        ? localizedEvents.map((e) => e.event_title).join(" + ")
        : lastEv.event_title;
    return {
      ...snap,
      event_title: joinedTitle,
      choice_label: lastEv.choice_label,
      events: localizedEvents,
    };
  }
  return snap;
}
