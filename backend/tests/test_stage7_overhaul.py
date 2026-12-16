from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

BACKEND_DIR = Path(__file__).resolve().parents[1]
REPO_ROOT = BACKEND_DIR.parent
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from agent import engine
from agent.schemas import StartSimulationRequest, StepSimulationRequest
from data.cities import build_fallback_destination_profile, get_fallback_shock_event, lookup_curated_city
from data.scenario_pidgin import SCENARIO_PIDGIN
from data.scenarios import ALL_SCENARIOS


class TestStage7LocalizationAndInvariance(unittest.TestCase):
    def test_all_948_scenarios_have_complete_pidgin_translations(self) -> None:
        self.assertEqual(len(ALL_SCENARIOS), 948)
        self.assertEqual(len(SCENARIO_PIDGIN), 948)
        for sc in ALL_SCENARIOS:
            self.assertIn(sc.id, SCENARIO_PIDGIN, f"Missing Pidgin translation for {sc.id}")
            tr = SCENARIO_PIDGIN[sc.id]
            self.assertTrue(tr["title"].strip(), f"Empty Pidgin title for {sc.id}")
            self.assertTrue(tr["description"].strip(), f"Empty Pidgin description for {sc.id}")
            self.assertNotEqual(tr["title"].strip(), sc.title.strip(), f"Untranslated title for {sc.id}")
            self.assertNotEqual(tr["description"].strip(), sc.description.strip(), f"Untranslated description for {sc.id}")
            for ch in sc.available_choices:
                self.assertIn(ch.id, tr["choices"], f"Missing Pidgin choice {ch.id} for {sc.id}")
                pg_ch = tr["choices"][ch.id]
                self.assertTrue(pg_ch["label"].strip(), f"Empty choice {ch.id} label for {sc.id}")
                self.assertTrue(pg_ch["summary"].strip(), f"Empty choice {ch.id} summary for {sc.id}")
                self.assertNotEqual(pg_ch["label"].strip(), ch.label.strip(), f"Untranslated choice {ch.id} label for {sc.id}")
                self.assertNotEqual(pg_ch["summary"].strip(), ch.summary.strip(), f"Untranslated choice {ch.id} summary for {sc.id}")

    def test_frontend_scenario_translations_match_backend_1_to_1(self) -> None:
        ts_path = REPO_ROOT / "frontend" / "src" / "lib" / "scenarioTranslations.ts"
        self.assertTrue(ts_path.exists(), "frontend/src/lib/scenarioTranslations.ts must exist")
        raw = ts_path.read_text(encoding="utf-8")
        marker = "export const SCENARIO_TRANSLATIONS: Record<string, BilingualScenarioEntry> = "
        idx = raw.index(marker) + len(marker)
        end_idx = raw.index(";\n\nexport function getLocalizedScenarioText")
        parsed = json.loads(raw[idx:end_idx])
        self.assertGreaterEqual(len(parsed), 288)
        for sid, entry in parsed.items():
            sc = next(s for s in ALL_SCENARIOS if s.id == sid)
            self.assertEqual(entry["en"]["title"], sc.title)
            self.assertEqual(entry["pg"]["title"], SCENARIO_PIDGIN[sc.id]["title"])
            self.assertEqual(entry["pg"]["description"], SCENARIO_PIDGIN[sc.id]["description"])

    def test_fallback_shocks_translate_choices_cleanly_in_pidgin(self) -> None:
        profile = build_fallback_destination_profile("Lisbon, Portugal")
        for month in range(1, 13):
            en_evt = get_fallback_shock_event(profile, month, "job_hunter", "english", [])
            pg_evt = get_fallback_shock_event(profile, month, "job_hunter", "pidgin", [])
            self.assertNotEqual(en_evt.title, pg_evt.title)
            self.assertNotEqual(en_evt.narrative, pg_evt.narrative)
            self.assertEqual(len(en_evt.choices), 3)
            self.assertEqual(len(pg_evt.choices), 3)
            for c_en, c_pg in zip(en_evt.choices, pg_evt.choices):
                self.assertEqual(c_en.cost_delta, c_pg.cost_delta)
                self.assertEqual(c_en.recurring_income_delta, c_pg.recurring_income_delta)
                self.assertEqual(c_en.stress_delta, c_pg.stress_delta)
                self.assertNotEqual(c_en.label, c_pg.label)

    def test_language_never_alters_12_month_financial_math_or_event_selection(self) -> None:
        journeys = [
            ("manchester", 18_000_000.0, "student"),
            ("toronto", 25_000_000.0, "job_hunter"),
            ("berlin", 22_000_000.0, "relocating_with_job"),
            ("houston", 28_000_000.0, "student"),
            ("dubai", 20_000_000.0, "relocating_with_job"),
            ("sydney", 26_000_000.0, "job_hunter"),
            ("kigali", 12_000_000.0, "relocating_with_job"),
        ]
        with patch.object(engine, "_get_genai_client", return_value=None):
            for dest, capital, pathway in journeys:
                st_en = engine.start_simulation(
                    StartSimulationRequest(
                        destination=dest,
                        starting_naira=capital,
                        pathway=pathway,  # type: ignore[arg-type]
                        language="english",
                        simulation_seed=777,
                    )
                ).state
                st_pg = engine.start_simulation(
                    StartSimulationRequest(
                        destination=dest,
                        starting_naira=capital,
                        pathway=pathway,  # type: ignore[arg-type]
                        language="pidgin",
                        simulation_seed=777,
                    )
                ).state

                choices = ("A", "B", "C")
                step_count = 0
                while st_en.status == "active" and step_count < 36:
                    pick = choices[step_count % 3]
                    self.assertEqual(st_pg.status, "active")
                    self.assertEqual(
                        st_en.current_event.event_id if st_en.current_event else None,
                        st_pg.current_event.event_id if st_pg.current_event else None,
                    )
                    if st_en.current_event and st_pg.current_event:
                        self.assertNotEqual(st_en.current_event.title, st_pg.current_event.title)
                    st_en = engine.step_simulation(
                        StepSimulationRequest(state=st_en, choice_id=pick)  # type: ignore[arg-type]
                    ).state
                    st_pg = engine.step_simulation(
                        StepSimulationRequest(state=st_pg, choice_id=pick)  # type: ignore[arg-type]
                    ).state
                    self.assertEqual(st_en.balance_local, st_pg.balance_local)
                    self.assertEqual(st_en.balance_naira, st_pg.balance_naira)
                    self.assertEqual(st_en.stress, st_pg.stress)
                    self.assertEqual(st_en.monthly_income_local, st_pg.monthly_income_local)
                    self.assertEqual(st_en.refundable_deposits_local, st_pg.refundable_deposits_local)
                    step_count += 1

                self.assertEqual(st_en.status, st_pg.status)
                v_en = engine.generate_verdict(st_en)
                v_pg = engine.generate_verdict(st_pg)
                self.assertEqual(v_en.final_balance_local, v_pg.final_balance_local)
                self.assertEqual(v_en.recommended_extra_naira_buffer, v_pg.recommended_extra_naira_buffer)
                self.assertEqual(v_en.biggest_money_drain_local, v_pg.biggest_money_drain_local)
                self.assertNotEqual(v_en.headline, v_pg.headline)
                self.assertEqual(len(v_pg.survival_tips), 3)

                # Kigali RWF amounts must stay whole integers
                if dest == "kigali":
                    self.assertEqual(v_pg.final_balance_local, round(v_pg.final_balance_local, 0))

    def test_all_13_upgraded_visual_assets_exist_and_are_non_trivial_webp(self) -> None:
        img_root = REPO_ROOT / "frontend" / "public" / "images"
        expected = [
            "hero-runway-los.webp",
            "cities/manchester.webp",
            "cities/toronto.webp",
            "cities/berlin.webp",
            "cities/houston.webp",
            "cities/dubai.webp",
            "cities/dublin.webp",
            "cities/sydney.webp",
            "cities/kigali.webp",
            "shocks/housing-bills.webp",
            "shocks/weather-health.webp",
            "shocks/work-hustle.webp",
            "shocks/fx-black-tax.webp",
        ]
        for rel in expected:
            p = img_root / rel
            self.assertTrue(p.exists(), f"Missing image asset: {rel}")
            size = p.stat().st_size
            self.assertGreater(size, 45_000, f"Asset {rel} suspiciously small ({size} bytes)")
            self.assertLess(size, 300_000, f"Asset {rel} unexpectedly heavy ({size} bytes)")

    def test_quiet_months_capped_at_max_two_and_unique_country_and_pathway_scenarios(self) -> None:
        from data.scenarios import SCENARIOS_BY_DESTINATION, SCENARIOS_BY_ID

        seen_by_country: dict[str, set[str]] = {}
        with patch.object(engine, "_get_genai_client", return_value=None):
            for dest in SCENARIOS_BY_DESTINATION:
                seen_by_country[dest] = set()
                seen_by_pw: dict[str, set[str]] = {}
                for pathway in ("student", "job_hunter", "relocating_with_job"):
                    st = engine.start_simulation(
                        StartSimulationRequest(
                            destination=dest,
                            starting_naira=80_000_000.0,
                            pathway=pathway,  # type: ignore[arg-type]
                            language="english",
                            simulation_seed=42,
                        ),
                        strict_db=True,
                    ).state
                    quiet_months = 0
                    pw_ids: set[str] = set()
                    for _ in range(40):
                        if st.status != "active":
                            break
                        if st.current_event is None:
                            quiet_months += 1
                        elif st.current_event.event_id:
                            seen_by_country[dest].add(st.current_event.event_id)
                            pw_ids.add(st.current_event.event_id)
                        st = engine.step_simulation(
                            StepSimulationRequest(state=st, choice_id="A")
                        ).state
                    self.assertLessEqual(
                        quiet_months,
                        2,
                        f"{dest}/{pathway} had {quiet_months} quiet months (expected <= 2)",
                    )
                    exclusives_fired = [
                        eid for eid in pw_ids if len(SCENARIOS_BY_ID[eid].affected_pathways) == 1
                    ]
                    self.assertGreaterEqual(
                        len(exclusives_fired),
                        2,
                        f"{dest}/{pathway} fired fewer than 2 pathway-exclusive scenarios: {exclusives_fired}",
                    )
                    seen_by_pw[pathway] = pw_ids

                # Pathways inside the same country must produce meaningfully distinct runs
                self.assertGreaterEqual(len(seen_by_pw["student"] ^ seen_by_pw["job_hunter"]), 4)
                self.assertGreaterEqual(len(seen_by_pw["student"] ^ seen_by_pw["relocating_with_job"]), 4)
                self.assertGreaterEqual(len(seen_by_pw["job_hunter"] ^ seen_by_pw["relocating_with_job"]), 4)

        # Ensure zero scenario IDs are shared between any two countries
        dest_list = list(seen_by_country.keys())
        for i in range(len(dest_list)):
            for j in range(i + 1, len(dest_list)):
                d1, d2 = dest_list[i], dest_list[j]
                overlap = seen_by_country[d1] & seen_by_country[d2]
                self.assertEqual(overlap, set(), f"Unexpected shared scenarios between {d1} and {d2}: {overlap}")

    def test_unsupported_country_rejected_in_strict_db_mode(self) -> None:
        for bad_dest in ("Wakanda", "Reykjavik, Iceland", "Lima, Peru", "Suva, Fiji"):
            with self.assertRaises(engine.UnsupportedDestinationError) as ctx:
                engine.resolve_destination(bad_dest, strict_db=True)
            self.assertIn("not yet in our verified country database", str(ctx.exception))

            with self.assertRaises(engine.UnsupportedDestinationError):
                engine.start_simulation(
                    StartSimulationRequest(
                        destination=bad_dest,
                        starting_naira=20_000_000.0,
                        pathway="student",
                        language="english",
                    ),
                    strict_db=True,
                )


if __name__ == "__main__":
    unittest.main()
