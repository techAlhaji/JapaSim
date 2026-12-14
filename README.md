# JapaSim — 12-Month Global Relocation Survival Simulator 🌍✈️

**JapaSim** turns relocating abroad from Nigeria into an interactive, month-by-month financial survival strategy game. Instead of static pre-departure cost calculators, JapaSim converts your Naira (`₦`) savings into local currency, deducts realistic Day-1 flights and housing deposits, and pits your bank balance and stress meter (`0–100%`) against 12 months of brutally realistic, country-specific AI shock dilemmas until you either **Survive Year 1** or **Go Broke / Burn Out**.

> **Global Any-Country Support:** Simulate relocating to **any country or city on Earth** — pick from curated Japa hubs (Manchester, Toronto, Berlin, Houston, Dubai, Dublin, Sydney, Kigali), launch 1-click presets, or type *any* custom destination (e.g., *Lisbon, Doha, Warsaw, Tokyo, Calgary, Johannesburg*) to dynamically profile its currency, NGN FX rate, upfront deposit rules, and monthly living burn.

---

## Tech Stack

- **Frontend (`frontend/`):** Next.js 14 (App Router, TypeScript), Tailwind CSS, `framer-motion`, `recharts` (dual-axis Bank Balance & Stress trajectory), `lucide-react`, `html-to-image` (1-click boarding-pass Verdict PNG export for X).
- **Backend (`backend/`):** Python + FastAPI + Uvicorn, official `google-genai` SDK (`GEMINI_MODEL` defaulting to `gemini-4-neon`) with strict Pydantic v2 structured JSON outputs and deterministic Python arithmetic + offline multi-currency fallbacks.

---

## Quickstart

### 1. Start the FastAPI Backend (`http://localhost:8000`)

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\pip install -r requirements.txt

# Configure your Gemini API key
Copy-Item .env.example .env
# Edit backend/.env and set GEMINI_API_KEY=...

.\.venv\Scripts\uvicorn main:app --reload --port 8000
```

*(Note: Even if `GEMINI_API_KEY` is omitted or rate-limited during a live demo, JapaSim automatically falls back to a multi-currency 55+ country estimator and 12-month curated shock bank in both Plain English and Nigerian Pidgin so the simulation never crashes.)*

### 2. Start the Next.js Frontend (`http://localhost:3000`)

```powershell
cd frontend
npm.cmd install
npm.cmd run dev
```

Open **http://localhost:3000** in your browser.

---

## API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/api/cities` | Returns featured global Japa hubs, FX baselines, and 1-click demo presets. |
| `POST` | `/api/cities/resolve` | Dynamically profiles any custom city/country worldwide into a `DestinationProfile`. |
| `POST` | `/api/simulate/start` | Converts `₦` savings, deducts Day-1 landing costs, and generates Month 1 `ShockEvent`. |
| `POST` | `/api/simulate/step` | Applies player choice (`A`/`B`/`C`), monthly fixed burn & income, checks win/loss, and generates next shock. |
| `POST` | `/api/simulate/verdict` | Computes biggest money drain, exact extra `₦` buffer needed, and AI post-mortem verdict (English or Pidgin). |
