from __future__ import annotations

import os
from pathlib import Path
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from agent.engine import (
    generate_verdict,
    resolve_destination,
    start_simulation,
    step_simulation,
)
from agent.schemas import (
    CitiesCatalogResponse,
    DestinationProfile,
    ResolveDestinationRequest,
    StartSimulationRequest,
    StepSimulationRequest,
    TurnResponse,
    VerdictRequest,
    VerdictResponse,
)
from data.cities import DEMO_PRESETS, FEATURED_CITIES

app = FastAPI(
    title="JapaSim API",
    description="12-Month Global Relocation Survival Simulator for Nigerians (Zura Hack MVP)",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
@app.get("/api/health")
def health_check() -> dict:
    load_dotenv(dotenv_path=Path(__file__).resolve().parent / ".env", override=True)
    key = os.getenv("GEMINI_API_KEY", "").strip()
    return {
        "status": "ok",
        "model": os.getenv("GEMINI_MODEL", "gemini-4-neon"),
        "ai_configured": bool(key and key != "your_gemini_api_key_here"),
    }


@app.get("/api/cities", response_model=CitiesCatalogResponse)
def get_cities_catalog() -> CitiesCatalogResponse:
    """Returns featured global Japa hubs, baseline FX rates, and 1-click judge demo presets."""
    return CitiesCatalogResponse(
        featured_cities=FEATURED_CITIES,
        presets=DEMO_PRESETS,
        supports_custom_destination=True,
    )


@app.post("/api/cities/resolve", response_model=DestinationProfile)
def api_resolve_destination(req: ResolveDestinationRequest) -> DestinationProfile:
    """Dynamically profiles ANY city or country worldwide via Gemini + multi-currency fallback."""
    try:
        return resolve_destination(req.destination)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Failed to resolve destination: {exc}") from exc


@app.post("/api/simulate/start", response_model=TurnResponse)
def api_start_simulation(req: StartSimulationRequest) -> TurnResponse:
    """Converts Naira savings, deducts Day-1 landing costs, and generates Month 1 Shock Event."""
    try:
        return start_simulation(req)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Failed to start simulation: {exc}") from exc


@app.post("/api/simulate/step", response_model=TurnResponse)
def api_step_simulation(req: StepSimulationRequest) -> TurnResponse:
    """Applies player choice, processes monthly cashflow, checks survival/game-over, and generates next shock."""
    try:
        return step_simulation(req)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Failed to advance simulation step: {exc}") from exc


@app.post("/api/simulate/verdict", response_model=VerdictResponse)
def api_generate_verdict(req: VerdictRequest) -> VerdictResponse:
    """Generates post-mortem survival analysis, biggest drain, and extra Naira buffer recommendation."""
    try:
        return generate_verdict(req.state)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Failed to generate verdict: {exc}") from exc
