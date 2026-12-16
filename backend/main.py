from __future__ import annotations

import logging
import math
import threading
import time
from collections import OrderedDict, deque
from typing import Deque, List, Tuple

from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware

from agent.engine import (
    UnsupportedDestinationError,
    _get_env_value,
    _sanitize_error_message,
    generate_verdict,
    resolve_destination,
    start_simulation,
    step_simulation,
)
from agent.schemas import (
    CitiesCatalogResponse,
    DestinationProfile,
    ResolveDestinationRequest,
    SearchableCitySummary,
    StartSimulationRequest,
    StepSimulationRequest,
    TurnResponse,
    VerdictRequest,
    VerdictResponse,
)
from data.cities import DEMO_PRESETS, FEATURED_CITIES, HOME_FEATURED_CITIES

logger = logging.getLogger("japasim.api")

AI_RATE_LIMITED_PATHS = frozenset(
    {
        "/api/cities/resolve",
        "/api/simulate/start",
        "/api/simulate/step",
        "/api/simulate/verdict",
    }
)

_DEFAULT_DEV_ORIGINS = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]


def _parse_int_env(name: str, default: int, *, min_value: int, max_value: int) -> int:
    raw = _get_env_value(name, "")
    if not raw:
        return default
    try:
        parsed = int(raw)
    except ValueError:
        logger.warning("Invalid integer for %s; falling back to default %d.", name, default)
        return default
    return max(min_value, min(max_value, parsed))


def _parse_bool_env(name: str, default: bool) -> bool:
    raw = _get_env_value(name, "").lower()
    if not raw:
        return default
    if raw in {"1", "true", "yes", "on"}:
        return True
    if raw in {"0", "false", "no", "off"}:
        return False
    logger.warning("Invalid boolean for %s; falling back to default %s.", name, default)
    return default


def get_allowed_origins() -> List[str]:
    """
    Build explicit CORS origin allowlist from environment configuration.
    - Never permits wildcard '*' (especially unsafe with credentials / production).
    - Uses ALLOWED_ORIGINS (comma-separated) when configured.
    - Falls back to localhost dev origins only in non-production environments.
    """
    env_name = _get_env_value("ENVIRONMENT", "development").lower()
    is_vercel = bool(_get_env_value("VERCEL", ""))
    is_production = env_name in {"production", "prod"} or is_vercel

    origins: List[str] = []
    raw_origins = _get_env_value("ALLOWED_ORIGINS", "")
    if raw_origins:
        for item in raw_origins.split(","):
            origin = item.strip().rstrip("/")
            if not origin or origin == "*":
                if origin == "*":
                    logger.warning("Wildcard '*' in ALLOWED_ORIGINS is ignored for security.")
                continue
            if origin.startswith(("http://", "https://")) and origin not in origins:
                origins.append(origin)

    vercel_url = _get_env_value("VERCEL_URL", "").strip().rstrip("/")
    if vercel_url:
        candidate = vercel_url if vercel_url.startswith(("http://", "https://")) else f"https://{vercel_url}"
        if candidate not in origins:
            origins.append(candidate)

    if not origins and not is_production:
        origins.extend(_DEFAULT_DEV_ORIGINS)

    return origins


class SlidingWindowRateLimiter:
    """
    Lightweight, thread-safe in-memory per-IP sliding-window rate limiter.
    Bounded to max_clients buckets so memory usage cannot grow unbounded.
    """

    def __init__(
        self,
        *,
        enabled: bool = True,
        window_seconds: int = 60,
        general_max: int = 120,
        ai_max: int = 30,
        max_clients: int = 2000,
    ) -> None:
        self.enabled = enabled
        self.window_seconds = window_seconds
        self.general_max = general_max
        self.ai_max = ai_max
        self.max_clients = max_clients
        self._lock = threading.Lock()
        self._buckets: "OrderedDict[Tuple[str, str], Deque[float]]" = OrderedDict()

    def reset(self) -> None:
        with self._lock:
            self._buckets.clear()

    def check(self, client_key: str, bucket_name: str, now: float | None = None) -> Tuple[bool, int, int, int]:
        """
        Check and record a request.
        Returns (allowed, limit, remaining, retry_after_seconds).
        """
        limit = self.ai_max if bucket_name == "ai" else self.general_max
        if not self.enabled:
            return True, limit, limit, 0

        ts = time.monotonic() if now is None else now
        cutoff = ts - self.window_seconds
        key = (bucket_name, client_key)

        with self._lock:
            dq = self._buckets.get(key)
            if dq is None:
                dq = deque()
                self._buckets[key] = dq
            else:
                self._buckets.move_to_end(key)

            while dq and dq[0] <= cutoff:
                dq.popleft()

            if len(dq) >= limit:
                retry_after = max(1, int(math.ceil(self.window_seconds - (ts - dq[0]))))
                return False, limit, 0, retry_after

            dq.append(ts)

            while len(self._buckets) > self.max_clients:
                self._buckets.popitem(last=False)

            remaining = max(0, limit - len(dq))
            return True, limit, remaining, 0


def _extract_client_ip(request: Request) -> str:
    forwarded = request.headers.get("x-forwarded-for", "").strip()
    if forwarded:
        first_ip = forwarded.split(",")[0].strip()
        if first_ip:
            return first_ip
    if request.client and request.client.host:
        return request.client.host
    return "unknown"


class RequestSecurityMiddleware(BaseHTTPMiddleware):
    """Enforces request payload size limits (HTTP 413) and per-IP rate limits (HTTP 429)."""

    def __init__(self, app, *, limiter: SlidingWindowRateLimiter, max_body_bytes: int) -> None:
        super().__init__(app)
        self.limiter = limiter
        self.max_body_bytes = max_body_bytes

    async def dispatch(self, request: Request, call_next):
        if request.method == "OPTIONS":
            return await call_next(request)

        # 1. Payload size guard (Content-Length fast check + actual body size check)
        if request.method in {"POST", "PUT", "PATCH"}:
            content_length = request.headers.get("content-length")
            if content_length:
                try:
                    declared_len = int(content_length)
                except ValueError:
                    return JSONResponse(
                        status_code=400,
                        content={"detail": "Invalid Content-Length header."},
                    )
                if declared_len > self.max_body_bytes:
                    return JSONResponse(
                        status_code=413,
                        content={"detail": "Request payload is too large."},
                    )

            body = await request.body()
            if len(body) > self.max_body_bytes:
                return JSONResponse(
                    status_code=413,
                    content={"detail": "Request payload is too large."},
                )

        # 2. Per-IP sliding-window rate limit
        client_ip = _extract_client_ip(request)
        bucket = "ai" if request.url.path in AI_RATE_LIMITED_PATHS else "general"
        allowed, limit, remaining, retry_after = self.limiter.check(client_ip, bucket)
        if not allowed:
            return JSONResponse(
                status_code=429,
                content={"detail": "Rate limit exceeded. Please wait before retrying."},
                headers={
                    "Retry-After": str(retry_after),
                    "X-RateLimit-Limit": str(limit),
                    "X-RateLimit-Remaining": "0",
                },
            )

        response = await call_next(request)
        response.headers["X-RateLimit-Limit"] = str(limit)
        response.headers["X-RateLimit-Remaining"] = str(remaining)
        return response


def create_app() -> FastAPI:
    application = FastAPI(
        title="JapaSim API",
        description="12-Month Global Relocation Survival Simulator for Nigerians (Zura Hack MVP)",
        version="1.0.0",
    )

    limiter = SlidingWindowRateLimiter(
        enabled=_parse_bool_env("RATE_LIMIT_ENABLED", True),
        window_seconds=_parse_int_env("RATE_LIMIT_WINDOW_SECONDS", 60, min_value=1, max_value=3600),
        general_max=_parse_int_env("RATE_LIMIT_GENERAL_MAX", 120, min_value=1, max_value=10000),
        ai_max=_parse_int_env("RATE_LIMIT_AI_MAX", 30, min_value=1, max_value=1000),
    )
    max_body_bytes = _parse_int_env("MAX_REQUEST_BODY_BYTES", 65_536, min_value=1024, max_value=1_048_576)

    application.state.rate_limiter = limiter
    application.state.max_body_bytes = max_body_bytes
    application.state.allowed_origins = get_allowed_origins()

    # Add security middleware first, then CORSMiddleware outermost so 413/429 responses
    # still receive proper CORS headers for allowed origins.
    application.add_middleware(
        RequestSecurityMiddleware,
        limiter=limiter,
        max_body_bytes=max_body_bytes,
    )
    application.add_middleware(
        CORSMiddleware,
        allow_origins=application.state.allowed_origins,
        allow_credentials=True,
        allow_methods=["GET", "POST", "OPTIONS"],
        allow_headers=["Content-Type", "Accept"],
    )

    @application.exception_handler(Exception)
    async def unhandled_exception_handler(request: Request, exc: Exception):
        logger.error("Unhandled error on %s: %s", request.url.path, _sanitize_error_message(exc))
        return JSONResponse(
            status_code=500,
            content={"detail": "An internal server error occurred. Please try again."},
        )

    @application.get("/health")
    @application.get("/api/health")
    def health_check() -> dict:
        key = _get_env_value("GEMINI_API_KEY", "")
        model = _get_env_value("GEMINI_MODEL", "gemini-4-neon") or "gemini-4-neon"
        return {
            "status": "ok",
            "model": model,
            "ai_configured": bool(key and key != "your_gemini_api_key_here"),
        }

    @application.get("/api/cities", response_model=CitiesCatalogResponse)
    def get_cities_catalog() -> CitiesCatalogResponse:
        """Returns 10 featured home-page hubs plus the full 60-country searchable verified directory."""
        return CitiesCatalogResponse(
            featured_cities=HOME_FEATURED_CITIES,
            presets=DEMO_PRESETS,
            supports_custom_destination=False,
            searchable_cities=[
                SearchableCitySummary(
                    id=c.id,
                    city_name=c.city_name,
                    country=c.country,
                    airport_code=c.airport_code,
                    flag_emoji=c.flag_emoji,
                    currency_code=c.currency_code,
                )
                for c in FEATURED_CITIES
            ],
            total_verified_countries=len(FEATURED_CITIES),
        )

    @application.post("/api/cities/resolve", response_model=DestinationProfile)
    def api_resolve_destination(req: ResolveDestinationRequest) -> DestinationProfile:
        """Resolves a city or country against JapaSim's verified real-country database."""
        try:
            return resolve_destination(req.destination, strict_db=True)
        except UnsupportedDestinationError as exc:
            raise HTTPException(
                status_code=404,
                detail=str(exc),
            ) from None
        except Exception as exc:
            logger.error("Destination resolution failed: %s", _sanitize_error_message(exc))
            raise HTTPException(
                status_code=500,
                detail="Unable to resolve destination at this time. Please try again.",
            ) from None

    @application.post("/api/simulate/start", response_model=TurnResponse)
    def api_start_simulation(req: StartSimulationRequest) -> TurnResponse:
        """Converts Naira savings, deducts Day-1 landing costs, and generates Month 1 country-specific events."""
        try:
            return start_simulation(req, strict_db=True)
        except UnsupportedDestinationError as exc:
            raise HTTPException(
                status_code=404,
                detail=str(exc),
            ) from None
        except Exception as exc:
            logger.error("Simulation start failed: %s", _sanitize_error_message(exc))
            raise HTTPException(
                status_code=500,
                detail="Unable to start simulation at this time. Please try again.",
            ) from None

    @application.post("/api/simulate/step", response_model=TurnResponse)
    def api_step_simulation(req: StepSimulationRequest) -> TurnResponse:
        """Applies player choice, processes monthly cashflow, checks survival/game-over, and generates next shock."""
        try:
            return step_simulation(req)
        except Exception as exc:
            logger.error("Simulation step failed: %s", _sanitize_error_message(exc))
            raise HTTPException(
                status_code=500,
                detail="Unable to process simulation step at this time. Please try again.",
            ) from None

    @application.post("/api/simulate/verdict", response_model=VerdictResponse)
    def api_generate_verdict(req: VerdictRequest) -> VerdictResponse:
        """Generates post-mortem survival analysis, biggest drain, and extra Naira buffer recommendation."""
        try:
            return generate_verdict(req.state)
        except Exception as exc:
            logger.error("Verdict generation failed: %s", _sanitize_error_message(exc))
            raise HTTPException(
                status_code=500,
                detail="Unable to generate survival verdict at this time. Please try again.",
            ) from None

    return application


app = create_app()
