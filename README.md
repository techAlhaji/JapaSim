# JapaSim - 12-Month Global Relocation Survival Simulator

**JapaSim** is a full-stack, interactive 12-month financial survival simulator built for Nigerians relocating abroad.

Unlike static pre-departure cost calculators that stop at the airport, JapaSim converts your starting Naira (`₦`) capital into your destination's local currency, deducts realistic Day-1 flights and refundable housing deposits, and flies you through **12 months of realistic, country-specific and visa-pathway-specific financial, administrative, work, and social dilemmas** until you either **Survive Month 12** or hit **Game Over** (`balance <= 0` or `stress >= 100%`).

---

## Core Highlights

- **60 Verified Countries Across 6 Regions:** 10 flagship relocation hubs preview on the home page with twilight cityscape cards, while all **60 verified countries** are instantly searchable via live autocomplete (with strict HTTP `404` rejection for unsupported or ambiguous locations).
- **948 Unique, Official-Source-Backed Scenarios:** Every verified country has its own dedicated, zero-overlap scenario pool covering real local institutions, taxes, transit passes, healthcare onboarding, seasonal weather, housing deposits, family remittances, and positive financial opportunities.
- **3 Distinct Relocation Pathways:** `Student`, `Job Hunter`, and `Relocating with Job` each carry distinct baseline incomes and pathway-exclusive scenarios (e.g., 20h/wk term-time caps and tuition instalments vs. sponsorship filters and zero-hour agency shifts vs. probation milestones, tax codes, and statutory bonuses).
- **Deterministic Multi-Event Financial Engine:** All currency conversion, upfront deductions, monthly cashflow, recurring multi-month effects, refundable escrow deposits, stress bounds, and final reserve shortfalls are computed deterministically in Python. AI never overrides financial math.
- **Complete Bilingual Localization (English & Nigerian Pidgin):** Switch seamlessly between crisp English and authentic Nigerian Pidgin at any point in the app (including mid-simulation) without resetting state or altering a single financial number.
- **Runway Telemetry UI & Immersive Flight Experience:**
  - Dark & Light cockpit themes with zero-flash persistence and custom typography (`Bricolage Grotesque`, `Inter`, `IBM Plex Mono`).
  - Cinematic **LOS -> Destination** takeoff sequence with live altitude/airspeed/distance telemetry and a synthesized Web Audio flying airplane engine soundscape (plus toggleable UI sound effects).
  - Active simulation sessions persist in `localStorage` across browser reloads; only explicit Abort/Reset returns to setup.
  - Readable post-simulation debrief hold followed by a **16:9 horizontal die-cut Ivory Boarding Pass** optimized for 1-click PNG export and sharing on X (Twitter).

---

## System Architecture

```mermaid
flowchart LR
    User["User Browser (Next.js 14)"] -->|GET /api/cities| API["FastAPI Backend"]
    User -->|POST /api/cities/resolve| API
    User -->|POST /api/simulate/start & step| API
    User -->|POST /api/simulate/verdict| API

    API --> Sec["Security Middleware (CORS, Rate Limits, Body Cap)"]
    Sec --> Engine["Deterministic Financial & Multi-Event Engine"]
    Engine --> Data["60 Verified Countries · 948 Bilingual Scenarios · ISO Currencies"]
    Engine -. "Optional Narrative Polish (15s Deadline)" .-> Gemini["Google Gemini (google-genai SDK)"]
    Engine -. "Offline / Quota Fallback" .-> Fallback["Deterministic Verdict & Scenario Bank"]
```

### Repository Layout

```text
JapaSim/
├── vercel.json                            # Vercel multi-service config (frontend + backend)
├── backend/
│   ├── main.py                            # FastAPI app, CORS, sliding-window rate limiter, API routes
│   ├── requirements.txt                   # Python dependencies (FastAPI, Pydantic v2, google-genai)
│   ├── .env.example                       # Documented environment variables template
│   ├── agent/
│   │   ├── engine.py                      # Deterministic financial simulation engine + hardened Gemini wrapper
│   │   ├── event_engine.py                # Deterministic multi-event scheduler, flags, recurring effects
│   │   └── schemas.py                     # Strict Pydantic v2 request/response/state schemas
│   ├── data/
│   │   ├── cities.py                      # 60 verified country profiles, 10 home hubs, strict resolver & aliases
│   │   ├── world_countries.py             # Verified registry for 44 global expansion countries
│   │   ├── currencies.py                  # ISO 4217 currency specs, decimal precision & locale formatters
│   │   ├── realism_schemas.py             # Typed TriggerSpec, ScenarioCandidate & SourceReference schemas
│   │   ├── terminology.py                 # Official local terminology glossary
│   │   ├── scenario_pidgin.py             # Central Nigerian Pidgin translation registry (all 948 scenarios)
│   │   └── scenarios/                     # Country-specific & pathway-exclusive scenario modules
│   └── tests/                             # 99 automated tests (financial, AI reliability, security, Stage 7)
└── frontend/
    ├── public/images/                     # Optimized WebP Lagos runway, 16 cityscapes & 4 shock banners
    └── src/
        ├── app/
        │   ├── layout.tsx                 # Bricolage Grotesque, Inter & IBM Plex Mono fonts + theme init
        │   ├── globals.css                # Dark/Light cockpit tokens & OpenType typographic refinements
        │   └── page.tsx                   # Setup, 60-country search autocomplete, flight & verdict flow
        ├── components/
        │   ├── SimulationDashboard.tsx    # Live telemetry, Recharts dual-axis chart, shock choices, flight log
        │   ├── FlightTakeoffOverlay.tsx   # 35s LOS -> Destination radar arc, live telemetry & audio
        │   ├── VerdictCard.tsx            # 16:9 X-ready horizontal ivory boarding pass + PNG export
        │   ├── AppPreferencesContext.tsx  # Persisted language, theme & sound preferences
        │   └── PreferencesControls.tsx    # Compact EN/Pidgin, Dark/Light & Sound toggle controls
        └── lib/
            ├── api.ts                     # Typed API client with 25s timeout & currency formatting
            ├── currencies.ts              # Frontend mirror of ISO 4217 currency formatting specs
            ├── i18n.ts                    # Centralized English & Nigerian Pidgin UI translation dictionary
            ├── scenarioTranslations.ts    # Bilingual client lookup for instant mid-run language switching
            ├── sound.ts                   # Zero-dependency Web Audio synthesizer + continuous jet engine loop
            └── types.ts                   # Shared TypeScript interfaces matching backend Pydantic schemas
```

---

## Global Coverage: 60 Verified Countries

**10 Featured Home-Page Hubs:**
Manchester (UK), Toronto (Canada), Berlin (Germany), Houston (USA), Dubai (UAE), Dublin (Ireland), Sydney (Australia), Kigali (Rwanda), Amsterdam (Netherlands), Paris (France).

**50 Additional Searchable Verified Countries:**

| Region | Searchable Destinations |
| :--- | :--- |
| **Europe (17)** | Helsinki (Finland), Lisbon (Portugal), Madrid (Spain), Milan (Italy), Stockholm (Sweden), Oslo (Norway), Copenhagen (Denmark), Zurich (Switzerland), Brussels (Belgium), Vienna (Austria), Warsaw (Poland), Prague (Czech Republic), Budapest (Hungary), Tallinn (Estonia), Vilnius (Lithuania), Valletta (Malta), Athens (Greece) |
| **Africa (11)** | Johannesburg (South Africa), Nairobi (Kenya), Accra (Ghana), Port Louis (Mauritius), Cairo (Egypt), Casablanca (Morocco), Gaborone (Botswana), Windhoek (Namibia), Dar es Salaam (Tanzania), Kampala (Uganda), Dakar (Senegal) |
| **Asia (10)** | Singapore, Tokyo (Japan), Seoul (South Korea), Kuala Lumpur (Malaysia), Shanghai (China), Bengaluru (India), Bangkok (Thailand), Hong Kong, Manila (Philippines), Ho Chi Minh City (Vietnam) |
| **Middle East & Eurasia (7)** | Doha (Qatar), Riyadh (Saudi Arabia), Manama (Bahrain), Kuwait City (Kuwait), Muscat (Oman), Istanbul (Turkey), Tbilisi (Georgia) |
| **Americas & Oceania (5)** | Auckland (New Zealand), São Paulo (Brazil), Mexico City (Mexico), Santiago (Chile), Kingston (Jamaica) |

---

## Deterministic Financial Engine

All simulation accounting is controlled strictly by Python (`backend/agent/engine.py` and `backend/agent/event_engine.py`):

1. **Currency Conversion & Day-1 Landing:** Converts `starting_naira` into local currency using the destination's verified FX baseline and deducts itemized Day-1 flight, refundable housing deposit, and setup costs. First-month rent is never double-counted between upfront costs and Month 1 burn.
2. **Monthly Progression:** Each month settles baseline monthly income (using each pathway's single source of truth with no duplicate reduction), baseline monthly living burn, active multi-month recurring effects, and shock choice consequences (`A`, `B`, or `C`).
3. **Refundable Escrow Accounting:** Refundable utility/tenancy deposits reduce available cash outflow but are tracked separately in `refundable_deposits_local` so they are never misclassified as permanently consumed expense drain in the final verdict.
4. **Win / Loss Rules:**
   - **Game Over (Broke):** `balance_local <= 0`
   - **Game Over (Burnout):** `stress >= 100`
   - **Survived:** Completes Month 12 with `balance_local > 0` and `stress < 100`
5. **Reserve Shortfall Calculation:** Recommended extra pre-departure Naira buffer is computed against a 3-month living-cost safety cushion and rounded upward to the next `₦50,000` (`math.ceil(raw / 50_000) * 50_000`) so positive shortfalls never round down to zero.

---

## AI Reliability & API Security

- **Hardened Gemini Integration:** Uses the official `google-genai` SDK with strict Pydantic structured outputs, 12s per-request timeout, 15s overall deadline budget across model fallbacks, XML prompt-injection sanitization, economic plausibility guards, and automatic deterministic fallback whenever Gemini is unavailable, rate-limited, or returns malformed data.
- **Strict Destination Disambiguation:** Exact city/country and alias matching with region qualifiers prevents silent collisions (e.g., `Indiana` never resolves to `India`, `Paris, Texas` never resolves to `Paris, France`, `London, Ontario` never resolves to `London, UK`).
- **API Protections:** Environment-driven `ALLOWED_ORIGINS` CORS policy (never wildcard `*` in production), sliding-window per-IP rate limiting (HTTP `429`), request body size limits (HTTP `413`), and credential-safe error redaction.

---

## API Reference

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/health` or `/api/health` | Service health status, configured Gemini model, and AI availability flag. |
| `GET` | `/api/cities` | Returns the 10 featured home-page hubs, 1-click demo presets, and the 60-country `searchable_cities` directory. |
| `POST` | `/api/cities/resolve` | Resolves a city or country against the 60-country verified database (returns HTTP `404` for unsupported/ambiguous inputs). |
| `POST` | `/api/simulate/start` | Initializes Month 1 state (`starting_naira`, `destination`, `pathway`, `language`) and schedules the opening event(s). |
| `POST` | `/api/simulate/step` | Applies player decision (`A`, `B`, or `C`), reconciles monthly cashflow/stress/recurring effects, and advances the simulation. |
| `POST` | `/api/simulate/verdict` | Generates the final post-mortem verdict, top expense drain, reserve recommendation, and survival tips in English or Pidgin. |

---

## Local Development Quickstart

### Prerequisites
- Python 3.11+
- Node.js 18+

### 1. Backend (`http://localhost:8000`)

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\pip install -r requirements.txt

# Copy and configure environment variables
Copy-Item .env.example .env
# Optional: set GEMINI_API_KEY in backend/.env (offline deterministic fallback works without a key)

.\.venv\Scripts\uvicorn main:app --reload --port 8000
```

### 2. Frontend (`http://localhost:3000`)

```powershell
cd frontend
npm.cmd install
npm.cmd run dev
```

Open **http://localhost:3000** in your browser.

### Key Environment Variables (`backend/.env`)

| Variable | Default | Purpose |
| :--- | :--- | :--- |
| `GEMINI_API_KEY` | *(optional)* | Google Gemini API key (server-side only; deterministic fallback activates automatically if omitted). |
| `GEMINI_MODEL` | `gemini-4-neon` | Primary Gemini model ID. |
| `ALLOWED_ORIGINS` | `http://localhost:3000` | Comma-separated list of allowed frontend CORS origins. |
| `RATE_LIMIT_ENABLED` | `true` | Enables sliding-window API rate limiting. |
| `RATE_LIMIT_AI_MAX` | `30` | Max requests per window for simulation/resolve/verdict endpoints. |
| `MAX_REQUEST_BODY_BYTES` | `65536` | Maximum accepted request payload size in bytes. |

---

## Deployment (Vercel Multi-Service)

The root [vercel.json](vercel.json) configures JapaSim as a single Vercel project with two services sharing one domain:
- `backend` (`root: "backend"`, `framework: "fastapi"`) mounted at `/api/(.*)`
- `frontend` (`root: "frontend"`, `framework: "nextjs"`) mounted at `/(.*)`

Set `GEMINI_API_KEY` and `ALLOWED_ORIGINS` in your Vercel project environment variables.

---

## Testing & Verification

### Backend Automated Suite (99 Tests)

```powershell
backend\.venv\Scripts\python.exe -m unittest discover -s backend\tests -v
```

Covers deterministic financial math, zero month-1 rent double-counting, refundable deposit accounting, multi-event scheduling across all 60 countries and 3 pathways, all 948 bilingual Pidgin translations, AI reliability/timeout/sanitization mocks, destination disambiguation, CORS, and rate limiting.

### Frontend Validation & Production Build

```powershell
cd frontend
npx.cmd tsc --noEmit
npm.cmd run build
```
