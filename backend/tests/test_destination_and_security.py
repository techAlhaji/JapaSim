from __future__ import annotations

import asyncio
import json
import os
import sys
import unittest
from pathlib import Path
from typing import Dict, List, Optional, Tuple
from unittest.mock import patch

BACKEND_DIR = Path(__file__).resolve().parents[1]
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from agent import engine
from data.cities import (
    FEATURED_CITIES,
    build_fallback_destination_profile,
    lookup_curated_city,
)
from main import create_app


def _asgi_request(
    app,
    method: str,
    path: str,
    *,
    body: Optional[bytes] = None,
    json_body: Optional[dict] = None,
    headers: Optional[Dict[str, str]] = None,
    client_ip: str = "127.0.0.1",
    include_content_length: bool = True,
) -> Tuple[int, Dict[str, str], bytes]:
    """
    Minimal in-process ASGI test runner (zero external dependencies, zero network sockets).
    Executes the full FastAPI middleware stack (CORS, payload size guard, rate limiter, routes).
    """
    req_headers: Dict[str, str] = {k.lower(): v for k, v in (headers or {}).items()}
    if json_body is not None:
        raw_body = json.dumps(json_body).encode("utf-8")
        req_headers.setdefault("content-type", "application/json")
    else:
        raw_body = body or b""

    if include_content_length and (raw_body or method in {"POST", "PUT", "PATCH"}):
        req_headers.setdefault("content-length", str(len(raw_body)))

    scope = {
        "type": "http",
        "asgi": {"version": "3.0"},
        "http_version": "1.1",
        "method": method.upper(),
        "scheme": "http",
        "path": path,
        "raw_path": path.encode("ascii"),
        "query_string": b"",
        "headers": [(k.encode("latin-1"), v.encode("latin-1")) for k, v in req_headers.items()],
        "client": (client_ip, 50000),
        "server": ("testserver", 80),
    }

    sent = False
    status_code = 500
    response_headers: Dict[str, str] = {}
    chunks: List[bytes] = []

    async def receive():
        nonlocal sent
        if not sent:
            sent = True
            return {"type": "http.request", "body": raw_body, "more_body": False}
        return {"type": "http.disconnect"}

    async def send(message):
        nonlocal status_code, response_headers
        if message["type"] == "http.response.start":
            status_code = message["status"]
            response_headers = {
                k.decode("latin-1").lower(): v.decode("latin-1")
                for k, v in message.get("headers", [])
            }
        elif message["type"] == "http.response.body":
            chunks.append(message.get("body", b""))

    asyncio.run(app(scope, receive, send))
    return status_code, response_headers, b"".join(chunks)


class TestDestinationResolver(unittest.TestCase):
    def test_exact_curated_matches(self) -> None:
        for city in FEATURED_CITIES:
            resolved = lookup_curated_city(city.id)
            self.assertIsNotNone(resolved)
            self.assertEqual(resolved.id, city.id)
            self.assertFalse(resolved.is_custom)
            self.assertEqual(resolved.currency_code, city.currency_code)

    def test_case_whitespace_and_punctuation_normalization(self) -> None:
        for query, expected_id in [
            ("  MANCHESTER,   UK!!  ", "manchester"),
            ("Toronto - Canada.", "toronto"),
            ("u.s.a.", "houston"),
            ("U.K.", "manchester"),
            ("  dubai ; u.a.e. ", "dubai"),
        ]:
            resolved = lookup_curated_city(query)
            self.assertIsNotNone(resolved, f"Expected curated match for {query!r}")
            self.assertEqual(resolved.id, expected_id)

    def test_known_aliases(self) -> None:
        for alias, expected_id in [
            ("uk", "manchester"),
            ("canada", "toronto"),
            ("germany", "berlin"),
            ("uae", "dubai"),
            ("houston, tx", "houston"),
            ("toronto, on", "toronto"),
            ("ireland", "dublin"),
            ("australia", "sydney"),
            ("rwanda", "kigali"),
        ]:
            resolved = build_fallback_destination_profile(alias)
            self.assertEqual(resolved.id, expected_id)
            self.assertFalse(resolved.is_custom)

    def test_indiana_never_resolves_to_india(self) -> None:
        indiana = build_fallback_destination_profile("Indiana")
        self.assertEqual(indiana.country, "United States")
        self.assertEqual(indiana.currency_code, "USD")
        self.assertNotEqual(indiana.country, "India")
        self.assertNotEqual(indiana.currency_code, "INR")

        indiana_usa = build_fallback_destination_profile("Indiana, USA")
        self.assertEqual(indiana_usa.country, "United States")
        self.assertEqual(indiana_usa.currency_code, "USD")

        india = build_fallback_destination_profile("India")
        self.assertEqual(india.country, "India")
        self.assertEqual(india.currency_code, "INR")

        mumbai = build_fallback_destination_profile("Mumbai, India")
        self.assertEqual(mumbai.city_name, "Mumbai")
        self.assertEqual(mumbai.country, "India")
        self.assertEqual(mumbai.currency_code, "INR")

    def test_paris_texas_never_resolves_to_paris_france(self) -> None:
        for query in ("Paris, Texas", "Paris, TX", "Paris, Texas, USA"):
            profile = build_fallback_destination_profile(query)
            self.assertEqual(profile.city_name, "Paris", query)
            self.assertEqual(profile.country, "United States", query)
            self.assertEqual(profile.currency_code, "USD", query)

        for query in ("Paris, France", "Paris"):
            profile = build_fallback_destination_profile(query)
            self.assertEqual(profile.city_name, "Paris", query)
            self.assertEqual(profile.country, "France", query)
            self.assertEqual(profile.currency_code, "EUR", query)

    def test_london_ontario_never_resolves_to_london_uk(self) -> None:
        for query in ("London, Ontario", "London, ON", "London, Ontario, Canada"):
            profile = build_fallback_destination_profile(query)
            self.assertEqual(profile.city_name, "London", query)
            self.assertEqual(profile.country, "Canada", query)
            self.assertEqual(profile.currency_code, "CAD", query)

        for query in ("London, UK", "London, United Kingdom", "London"):
            profile = build_fallback_destination_profile(query)
            self.assertEqual(profile.city_name, "London", query)
            self.assertEqual(profile.country, "United Kingdom", query)
            self.assertEqual(profile.currency_code, "GBP", query)

    def test_curated_city_with_conflicting_qualifier_does_not_collide(self) -> None:
        profile = build_fallback_destination_profile("Manchester, NH")
        self.assertEqual(profile.city_name, "Manchester")
        self.assertEqual(profile.country, "United States")
        self.assertEqual(profile.currency_code, "USD")
        self.assertTrue(profile.is_custom)

    def test_unknown_destinations_return_safe_neutral_fallback(self) -> None:
        profile = build_fallback_destination_profile("Atlantis")
        self.assertEqual(profile.city_name, "Atlantis")
        self.assertEqual(profile.currency_code, "USD")
        self.assertTrue(profile.is_custom)
        self.assertGreater(profile.fx_rate, 0)
        self.assertGreater(profile.monthly_burn_local, 0)

    def test_ambiguous_single_destination_returns_disambiguation_fallback(self) -> None:
        georgia = build_fallback_destination_profile("Georgia")
        self.assertIn("Ambiguous destination", georgia.visa_notes)
        self.assertEqual(georgia.currency_code, "USD")

        springfield = build_fallback_destination_profile("Springfield")
        self.assertIn("Ambiguous destination", springfield.visa_notes)

        # Qualified forms resolve deterministically without ambiguity
        atlanta_ga = build_fallback_destination_profile("Atlanta, Georgia")
        self.assertEqual(atlanta_ga.country, "United States")
        self.assertEqual(atlanta_ga.currency_code, "USD")

        tbilisi = build_fallback_destination_profile("Tbilisi")
        self.assertEqual(tbilisi.country, "Georgia")
        self.assertEqual(tbilisi.currency_code, "GEL")


class TestApiSecurityAndSmoke(unittest.TestCase):
    def _make_app_with_env(self, env_overrides: Dict[str, str]):
        def fake_get_env(name: str, default: str = "") -> str:
            if name in env_overrides:
                return env_overrides[name]
            return default

        with patch("main._get_env_value", side_effect=fake_get_env):
            return create_app()

    def test_cors_dev_default_and_explicit_origins(self) -> None:
        dev_app = self._make_app_with_env({"ENVIRONMENT": "development"})
        status, headers, _ = _asgi_request(
            dev_app, "GET", "/api/cities", headers={"Origin": "http://localhost:3000"}
        )
        self.assertEqual(status, 200)
        self.assertEqual(headers.get("access-control-allow-origin"), "http://localhost:3000")

        status, headers, _ = _asgi_request(
            dev_app, "GET", "/api/cities", headers={"Origin": "https://evil.example"}
        )
        self.assertEqual(status, 200)
        self.assertNotIn("access-control-allow-origin", headers)

        custom_app = self._make_app_with_env(
            {
                "ENVIRONMENT": "production",
                "ALLOWED_ORIGINS": "https://japasim.vercel.app, https://www.japasim.com/",
            }
        )
        status, headers, _ = _asgi_request(
            custom_app, "GET", "/api/cities", headers={"Origin": "https://www.japasim.com"}
        )
        self.assertEqual(status, 200)
        self.assertEqual(headers.get("access-control-allow-origin"), "https://www.japasim.com")

        status, headers, _ = _asgi_request(
            custom_app, "GET", "/api/cities", headers={"Origin": "http://localhost:3000"}
        )
        self.assertEqual(status, 200)
        self.assertNotIn("access-control-allow-origin", headers)

    def test_cors_production_never_allows_wildcard_or_unconfigured_origins(self) -> None:
        prod_app = self._make_app_with_env(
            {
                "ENVIRONMENT": "production",
                "ALLOWED_ORIGINS": "*",
            }
        )
        self.assertEqual(prod_app.state.allowed_origins, [])
        status, headers, _ = _asgi_request(
            prod_app, "GET", "/api/cities", headers={"Origin": "https://attacker.example"}
        )
        self.assertEqual(status, 200)
        self.assertNotIn("access-control-allow-origin", headers)

    def test_rate_limit_ai_endpoint_returns_429_with_retry_after(self) -> None:
        app = self._make_app_with_env(
            {
                "RATE_LIMIT_ENABLED": "true",
                "RATE_LIMIT_WINDOW_SECONDS": "60",
                "RATE_LIMIT_AI_MAX": "2",
                "RATE_LIMIT_GENERAL_MAX": "10",
            }
        )
        with patch.object(engine, "_get_genai_client", return_value=None):
            for _ in range(2):
                status, _, _ = _asgi_request(
                    app,
                    "POST",
                    "/api/cities/resolve",
                    json_body={"destination": "Manchester"},
                    client_ip="10.0.0.1",
                )
                self.assertEqual(status, 200)

            status, headers, raw = _asgi_request(
                app,
                "POST",
                "/api/cities/resolve",
                json_body={"destination": "Manchester"},
                client_ip="10.0.0.1",
            )
            self.assertEqual(status, 429)
            self.assertIn("retry-after", headers)
            self.assertGreaterEqual(int(headers["retry-after"]), 1)
            self.assertEqual(headers.get("x-ratelimit-remaining"), "0")
            self.assertIn("Rate limit exceeded", json.loads(raw)["detail"])

            # Separate client IP is tracked independently
            status_other, _, _ = _asgi_request(
                app,
                "POST",
                "/api/cities/resolve",
                json_body={"destination": "Manchester"},
                client_ip="10.0.0.2",
            )
            self.assertEqual(status_other, 200)

    def test_rate_limit_general_endpoint_returns_429(self) -> None:
        app = self._make_app_with_env(
            {
                "RATE_LIMIT_ENABLED": "true",
                "RATE_LIMIT_WINDOW_SECONDS": "60",
                "RATE_LIMIT_GENERAL_MAX": "2",
                "RATE_LIMIT_AI_MAX": "10",
            }
        )
        for _ in range(2):
            status, _, _ = _asgi_request(app, "GET", "/api/cities", client_ip="10.0.0.9")
            self.assertEqual(status, 200)

        status, headers, _ = _asgi_request(app, "GET", "/api/cities", client_ip="10.0.0.9")
        self.assertEqual(status, 429)
        self.assertIn("retry-after", headers)

    def test_malformed_and_missing_env_config_uses_safe_defaults(self) -> None:
        app = self._make_app_with_env(
            {
                "GEMINI_API_KEY": "",
                "RATE_LIMIT_ENABLED": "not-a-bool",
                "RATE_LIMIT_AI_MAX": "invalid-int",
                "MAX_REQUEST_BODY_BYTES": "bad-size",
            }
        )
        self.assertTrue(app.state.rate_limiter.enabled)
        self.assertEqual(app.state.rate_limiter.ai_max, 30)
        self.assertEqual(app.state.max_body_bytes, 65_536)

        with patch("main._get_env_value", side_effect=lambda k, d="": d):
            status, _, raw = _asgi_request(app, "GET", "/health")
        self.assertEqual(status, 200)
        payload = json.loads(raw)
        self.assertEqual(payload["status"], "ok")
        self.assertFalse(payload["ai_configured"])

    def test_oversized_payload_rejected_with_413(self) -> None:
        app = self._make_app_with_env({"MAX_REQUEST_BODY_BYTES": "1024"})
        big_payload = {"destination": "A" * 2048}

        # With Content-Length header
        status, _, raw = _asgi_request(app, "POST", "/api/cities/resolve", json_body=big_payload)
        self.assertEqual(status, 413)
        self.assertIn("too large", json.loads(raw)["detail"].lower())

        # Without Content-Length header (chunked/omitted)
        status_no_cl, _, _ = _asgi_request(
            app,
            "POST",
            "/api/cities/resolve",
            json_body=big_payload,
            include_content_length=False,
        )
        self.assertEqual(status_no_cl, 413)

    def test_invalid_payloads_rejected_with_422(self) -> None:
        app = self._make_app_with_env({})

        # Whitespace-only destination
        status, _, _ = _asgi_request(
            app, "POST", "/api/cities/resolve", json_body={"destination": "     "}
        )
        self.assertEqual(status, 422)

        # Out-of-bounds starting_naira
        status, _, _ = _asgi_request(
            app,
            "POST",
            "/api/simulate/start",
            json_body={
                "destination": "Manchester",
                "starting_naira": 100,
                "pathway": "student",
                "language": "english",
            },
        )
        self.assertEqual(status, 422)

    def test_internal_exception_hides_secrets_and_raw_details(self) -> None:
        app = self._make_app_with_env({})
        secret_exc = RuntimeError("Upstream error for key=AIzaSySuperSecretValue123456")
        with patch("main.resolve_destination", side_effect=secret_exc):
            status, _, raw = _asgi_request(
                app, "POST", "/api/cities/resolve", json_body={"destination": "Paris, Texas"}
            )
        self.assertEqual(status, 500)
        body_text = raw.decode("utf-8")
        self.assertNotIn("AIzaSySuperSecretValue123456", body_text)
        self.assertNotIn("Upstream error", body_text)
        self.assertIn("Unable to resolve destination", json.loads(raw)["detail"])

    def test_env_example_exists_and_has_no_real_secrets(self) -> None:
        env_example = BACKEND_DIR / ".env.example"
        self.assertTrue(env_example.exists(), "backend/.env.example must exist")
        content = env_example.read_text(encoding="utf-8")
        for required_key in (
            "GEMINI_API_KEY=",
            "GEMINI_MODEL=",
            "ENVIRONMENT=",
            "ALLOWED_ORIGINS=",
            "RATE_LIMIT_ENABLED=",
            "RATE_LIMIT_WINDOW_SECONDS=",
            "RATE_LIMIT_GENERAL_MAX=",
            "RATE_LIMIT_AI_MAX=",
            "MAX_REQUEST_BODY_BYTES=",
        ):
            self.assertIn(required_key, content)
        self.assertNotIn("AIza", content)

    def test_full_api_smoke_journey_offline(self) -> None:
        app = self._make_app_with_env({"RATE_LIMIT_ENABLED": "true"})

        with patch.object(engine, "_get_genai_client", return_value=None):
            # 1. Health endpoints
            for path in ("/health", "/api/health"):
                status, _, raw = _asgi_request(app, "GET", path)
                self.assertEqual(status, 200)
                self.assertEqual(json.loads(raw)["status"], "ok")

            # 2. Cities catalog
            status, _, raw = _asgi_request(app, "GET", "/api/cities")
            self.assertEqual(status, 200)
            catalog = json.loads(raw)
            self.assertEqual(len(catalog["featured_cities"]), 10)
            self.assertEqual(catalog["total_verified_countries"], 60)
            self.assertEqual(len(catalog["searchable_cities"]), 60)
            self.assertFalse(catalog["supports_custom_destination"])

            # 3a. Unsupported destination returns clear 404 error
            status, _, raw = _asgi_request(
                app,
                "POST",
                "/api/cities/resolve",
                json_body={"destination": "London, Ontario"},
            )
            self.assertEqual(status, 404)
            self.assertIn("not yet in our verified country database", json.loads(raw)["detail"])

            # 3b. Supported DB destination resolves cleanly (Toronto, Canada -> CAD)
            status, _, raw = _asgi_request(
                app,
                "POST",
                "/api/cities/resolve",
                json_body={"destination": "Toronto, Canada"},
            )
            self.assertEqual(status, 200)
            resolved = json.loads(raw)
            self.assertEqual(resolved["city_name"], "Toronto")
            self.assertEqual(resolved["country"], "Canada")
            self.assertEqual(resolved["currency_code"], "CAD")

            # 4. Start simulation
            status, _, raw = _asgi_request(
                app,
                "POST",
                "/api/simulate/start",
                json_body={
                    "destination": "Toronto, Canada",
                    "starting_naira": 25_000_000,
                    "pathway": "job_hunter",
                    "language": "english",
                    "resolved_profile": resolved,
                },
            )
            self.assertEqual(status, 200)
            turn = json.loads(raw)
            state = turn["state"]
            self.assertEqual(state["month"], 1)
            self.assertEqual(state["country"], "Canada")
            self.assertIsNotNone(state["current_event"])

            # 5. Step through Month 1's events cleanly until Month 2
            state2 = state
            while state2["month"] == 1 and state2["status"] == "active":
                status, _, raw = _asgi_request(
                    app,
                    "POST",
                    "/api/simulate/step",
                    json_body={"state": state2, "choice_id": "B"},
                )
                self.assertEqual(status, 200)
                state2 = json.loads(raw)["state"]
            self.assertEqual(state2["month"], 2)
            self.assertEqual(len(state2["history"]), 2)  # Landing snapshot + Month 1

            # 6. Verdict endpoint
            state2["status"] = "survived"
            status, _, raw = _asgi_request(
                app,
                "POST",
                "/api/simulate/verdict",
                json_body={"state": state2},
            )
            self.assertEqual(status, 200)
            verdict = json.loads(raw)
            self.assertEqual(verdict["status"], "survived")
            self.assertEqual(len(verdict["survival_tips"]), 3)


if __name__ == "__main__":
    unittest.main()
