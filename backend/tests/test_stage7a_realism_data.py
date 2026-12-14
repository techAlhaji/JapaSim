from __future__ import annotations

import json
import re
import subprocess
import sys
import unittest
from pathlib import Path
from pydantic import ValidationError

BACKEND_DIR = Path(__file__).resolve().parents[1]
REPO_ROOT = BACKEND_DIR.parent
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from data.cities import FEATURED_CITY_MAP
from data.currencies import CURRENCY_BY_CODE, CURRENCY_SPECS, format_currency_amount
from data.realism_schemas import (
    FinancialEffect,
    RecurringEffect,
    ScenarioCandidate,
    ScenarioChoice,
    SourceReference,
    StressEffect,
    TriggerSpec,
)
from data.scenarios import (
    ALL_SCENARIOS,
    SCENARIOS_BY_DESTINATION,
    SCENARIOS_BY_ID,
    validate_scenario_registry,
)
from data.scenarios._builder import build_trigger_spec
from data.terminology import TERMINOLOGY_BY_DESTINATION, TERMINOLOGY_GLOSSARY

EXPECTED_DESTINATIONS = {
    "manchester": ("GB", "GBP"),
    "toronto": ("CA", "CAD"),
    "berlin": ("DE", "EUR"),
    "houston": ("US", "USD"),
    "dubai": ("AE", "AED"),
    "dublin": ("IE", "EUR"),
    "sydney": ("AU", "AUD"),
    "kigali": ("RW", "RWF"),
}


def _minimal_valid_scenario_kwargs(**overrides) -> dict:
    base = dict(
        id="uk_man_test_valid",
        country_code="GB",
        destination_id="manchester",
        title="Valid Test Scenario",
        description="A realistic newcomer test scenario description with sufficient length.",
        category="financial",
        affected_pathways=["student"],
        likelihood_class="conditional",
        severity="moderate",
        trigger_conditions=TriggerSpec(min_month=1, max_month=6, required_flags=["enrolled_student"]),
        financial_effect=FinancialEffect(
            effect_type="one_time_expense",
            currency_code="GBP",
            cost_status="research_pending",
            basis_note="Variable market cost pending calibration.",
        ),
        stress_effect=StressEffect(direction="increase", intensity="low", note="Minor admin load."),
        recurring_effect=RecurringEffect(applies_to_future_months=False),
        duration="one_time",
        available_choices=[
            ScenarioChoice(
                id="A",
                label="Option A",
                summary="Resolve promptly.",
                financial_effect_type="one_time_expense",
                stress_direction="decrease",
            ),
            ScenarioChoice(
                id="B",
                label="Option B",
                summary="Defer action.",
                financial_effect_type="non_financial",
                stress_direction="increase",
            ),
        ],
        regional_qualification="England-specific test qualification.",
        source_references=[
            SourceReference(
                authority="GOV.UK",
                title="Test Official Guidance",
                url="https://www.gov.uk/test",
                verified_at="2026-12-14",
            )
        ],
        last_verified_at="2026-12-14",
    )
    base.update(overrides)
    return base


class TestStage7ACurrencyReference(unittest.TestCase):
    def test_all_required_currencies_present_with_valid_iso_metadata(self) -> None:
        required_codes = {"GBP", "CAD", "EUR", "USD", "AED", "AUD", "RWF", "NGN"}
        self.assertTrue(required_codes.issubset(set(CURRENCY_BY_CODE.keys())))
        self.assertEqual(len(CURRENCY_SPECS), len(CURRENCY_BY_CODE))

        for code in required_codes:
            spec = CURRENCY_BY_CODE[code]
            self.assertRegex(spec.iso_code, r"^[A-Z]{3}$")
            self.assertRegex(spec.iso_numeric, r"^\d{3}$")
            self.assertTrue(spec.major_unit)
            self.assertTrue(spec.source.url.startswith("https://"))

    def test_decimal_precision_minor_units_and_cash_rounding_distinction(self) -> None:
        # RWF has 0 decimal precision in ISO 4217 and no circulating centimes
        rwf = CURRENCY_BY_CODE["RWF"]
        self.assertEqual(rwf.decimal_precision, 0)
        self.assertIsNone(rwf.minor_unit_factor)

        for code in ("GBP", "CAD", "EUR", "USD", "AED", "AUD", "NGN"):
            spec = CURRENCY_BY_CODE[code]
            self.assertEqual(spec.decimal_precision, 2, code)
            self.assertEqual(spec.minor_unit_factor, 100, code)
            self.assertIsNotNone(spec.minor_unit, code)

        # CAD and AUD explicitly distinguish 5-cent cash rounding from 2-decimal electronic precision
        self.assertIn("5¢", CURRENCY_BY_CODE["CAD"].cash_handling_note)
        self.assertIn("2-decimal", CURRENCY_BY_CODE["CAD"].cash_handling_note)
        self.assertIn("5c", CURRENCY_BY_CODE["AUD"].cash_handling_note)
        self.assertIn("2-decimal", CURRENCY_BY_CODE["AUD"].cash_handling_note)

    def test_locale_aware_formatting_for_all_destination_currencies(self) -> None:
        self.assertEqual(format_currency_amount(1234.56, "GBP"), "£1,234.56")
        self.assertEqual(format_currency_amount(1234.56, "CAD"), "C$1,234.56")
        self.assertEqual(format_currency_amount(1234.56, "EUR", destination_id="berlin"), "1.234,56 €")
        self.assertEqual(format_currency_amount(1234.56, "EUR", destination_id="dublin"), "€1,234.56")
        self.assertEqual(format_currency_amount(1234.56, "USD"), "$1,234.56")
        self.assertEqual(format_currency_amount(1234.5, "AED"), "AED 1,234.50")
        self.assertEqual(format_currency_amount(1234.56, "AUD"), "A$1,234.56")
        self.assertEqual(format_currency_amount(125000.4, "RWF"), "RWF 125,000")
        self.assertEqual(format_currency_amount(-45000, "RWF"), "-RWF 45,000")
        self.assertEqual(format_currency_amount(18_000_000, "NGN", include_decimals=False), "₦18,000,000")

    def test_frontend_and_backend_currency_metadata_field_for_field_parity(self) -> None:
        ts_path = REPO_ROOT / "frontend" / "src" / "lib" / "currencies.ts"
        self.assertTrue(ts_path.exists())

        # Transpile/evaluate CURRENCY_SPECS from frontend/src/lib/currencies.ts via node (no external deps)
        ts_source = ts_path.read_text(encoding="utf-8")
        match = re.search(
            r"export const CURRENCY_SPECS:\s*Record<[^>]+>\s*=\s*(\{[\s\S]*?\n\});",
            ts_source,
        )
        self.assertIsNotNone(match, "Could not locate CURRENCY_SPECS object in frontend/src/lib/currencies.ts")
        js_expr = f"console.log(JSON.stringify({match.group(1)}))"
        proc = subprocess.run(
            ["node", "-e", js_expr],
            capture_output=True,
            text=True,
            check=True,
        )
        fe_specs = json.loads(proc.stdout)

        self.assertEqual(set(fe_specs.keys()), set(CURRENCY_BY_CODE.keys()))
        for code, be in CURRENCY_BY_CODE.items():
            fe = fe_specs[code]
            self.assertEqual(fe["isoCode"], be.iso_code)
            self.assertEqual(fe["isoNumeric"], be.iso_numeric)
            self.assertEqual(fe["currencyName"], be.currency_name)
            self.assertEqual(fe["countries"], be.countries)
            self.assertEqual(fe["destinationIds"], be.destination_ids)
            self.assertEqual(fe["symbol"], be.symbol)
            self.assertEqual(fe["symbolPosition"], be.symbol_position)
            self.assertEqual(fe["symbolSpace"], be.symbol_space)
            self.assertEqual(fe["displayConvention"], be.display_convention)
            self.assertEqual(fe["majorUnit"], be.major_unit)
            self.assertEqual(fe["minorUnit"], be.minor_unit)
            self.assertEqual(fe["minorUnitFactor"], be.minor_unit_factor)
            self.assertEqual(fe["decimalPrecision"], be.decimal_precision)
            self.assertEqual(fe["thousandsSeparator"], be.thousands_separator)
            self.assertEqual(fe["decimalSeparator"], be.decimal_separator)
            self.assertEqual(fe["locale"], be.locale)
            self.assertEqual(fe["banknoteDenominations"], be.banknote_denominations)
            self.assertEqual(fe["coinDenominations"], be.coin_denominations)
            self.assertEqual(fe["cashHandlingNote"], be.cash_handling_note)
            self.assertEqual(fe["source"]["authority"], be.source.authority)
            self.assertEqual(fe["source"]["title"], be.source.title)
            self.assertEqual(fe["source"]["url"], be.source.url)
            self.assertEqual(fe["source"]["sourceTier"], be.source.source_tier)
            self.assertEqual(fe["source"]["verifiedAt"], be.source.verified_at)


class TestStage7ATerminologyGlossary(unittest.TestCase):
    def test_unique_ids_full_expansions_and_sources(self) -> None:
        ids = [entry.id for entry in TERMINOLOGY_GLOSSARY]
        self.assertEqual(len(ids), len(set(ids)), "Duplicate terminology IDs found")
        self.assertGreaterEqual(len(TERMINOLOGY_GLOSSARY), 48)

        for dest_id in EXPECTED_DESTINATIONS:
            self.assertGreaterEqual(
                len(TERMINOLOGY_BY_DESTINATION.get(dest_id, [])),
                6,
                f"Expected >= 6 glossary entries for {dest_id}",
            )

        for entry in TERMINOLOGY_GLOSSARY:
            self.assertTrue(entry.full_meaning.strip())
            self.assertTrue(entry.plain_english.strip())
            self.assertTrue(entry.nigerian_context.strip())
            self.assertTrue(entry.source.url.startswith("https://"))
            self.assertIn(entry.destination_id, FEATURED_CITY_MAP)

    def test_obsolete_terms_explicitly_marked_with_replacements(self) -> None:
        obsolete_entries = [e for e in TERMINOLOGY_GLOSSARY if e.is_obsolete]
        obsolete_ids = {e.id for e in obsolete_entries}
        for expected_obsolete in (
            "uk_brp_obsolete",
            "ca_ohip_wait_obsolete",
            "de_gez_obsolete",
            "ie_gnib_obsolete",
            "rw_centime_obsolete",
        ):
            self.assertIn(expected_obsolete, obsolete_ids)

        for entry in obsolete_entries:
            self.assertTrue(entry.replaced_by and len(entry.replaced_by.strip()) >= 3, entry.id)

    def test_conditional_terms_are_not_marked_mandatory_universal(self) -> None:
        by_id = {e.id: e for e in TERMINOLOGY_GLOSSARY}
        for conditional_id in (
            "uk_council_tax",
            "ca_ohip",
            "us_fica",
            "ae_iloe",
            "au_medicare",
            "rw_mutuelle",
        ):
            self.assertEqual(
                by_id[conditional_id].applicability,
                "conditional",
                f"{conditional_id} must be conditional, not universally mandatory",
            )


class TestStage7AScenarioLibrary(unittest.TestCase):
    def test_minimum_15_scenarios_per_destination_and_120_total(self) -> None:
        self.assertEqual(set(SCENARIOS_BY_DESTINATION.keys()), set(EXPECTED_DESTINATIONS.keys()))
        self.assertGreaterEqual(len(ALL_SCENARIOS), 120)
        for dest_id, scenarios in SCENARIOS_BY_DESTINATION.items():
            self.assertGreaterEqual(len(scenarios), 15, f"{dest_id} has fewer than 15 scenarios")

    def test_unique_ids_valid_references_and_all_five_categories_covered(self) -> None:
        self.assertEqual(len(ALL_SCENARIOS), len(SCENARIOS_BY_ID), "Duplicate scenario IDs detected")
        validate_scenario_registry(ALL_SCENARIOS)

        required_categories = {
            "financial",
            "administrative",
            "employment_education",
            "social_personal",
            "positive_opportunity",
        }

        for dest_id, (expected_country, expected_currency) in EXPECTED_DESTINATIONS.items():
            scenarios = SCENARIOS_BY_DESTINATION[dest_id]
            present_categories = {s.category for s in scenarios}
            self.assertEqual(
                present_categories,
                required_categories,
                f"{dest_id} missing scenario categories: {required_categories - present_categories}",
            )

            for s in scenarios:
                self.assertEqual(s.destination_id, dest_id)
                self.assertEqual(s.country_code, expected_country)
                self.assertIsInstance(s.trigger_conditions, TriggerSpec)
                self.assertGreaterEqual(s.max_occurrences, 1)
                self.assertLessEqual(s.max_occurrences, 12)
                if s.financial_effect.currency_code is not None:
                    self.assertEqual(s.financial_effect.currency_code, expected_currency)
                self.assertGreaterEqual(len(s.affected_pathways), 1)
                self.assertGreaterEqual(len(s.source_references), 1)
                for src_ref in s.source_references:
                    self.assertTrue(src_ref.url.startswith("https://"))

    def test_all_120_scenarios_satisfy_recurrence_and_percentage_invariants(self) -> None:
        for s in ALL_SCENARIOS:
            fe = s.financial_effect
            if fe.effect_type in ("recurring_expense", "recurring_income"):
                self.assertNotEqual(s.duration, "one_time", s.id)
                self.assertTrue(s.recurring_effect.applies_to_future_months, s.id)
            if fe.effect_type in ("one_time_expense", "one_time_income"):
                self.assertFalse(s.recurring_effect.applies_to_future_months, s.id)
            if fe.effect_type == "percentage_change":
                self.assertIsNotNone(fe.percentage_base, s.id)
            else:
                self.assertIsNone(fe.percentage_base, s.id)
                self.assertIsNone(fe.percentage_delta, s.id)

            if fe.cost_status in ("research_pending", "not_applicable"):
                self.assertIsNone(fe.amount_min, f"{s.id} should not fabricate amount_min")
                self.assertIsNone(fe.amount_max, f"{s.id} should not fabricate amount_max")
            elif fe.cost_status == "verified_official":
                has_official_figure = (
                    fe.amount_min is not None
                    or fe.amount_max is not None
                    or fe.percentage_delta is not None
                )
                self.assertTrue(has_official_figure, f"{s.id} marked verified_official without value")
                self.assertTrue(
                    any(r.source_tier == "official" for r in s.source_references),
                    f"{s.id} marked verified_official without official source",
                )

    def test_schema_rejects_invalid_recurrence_percentage_trigger_and_self_deps(self) -> None:
        # 1. recurring_income + duration="one_time" rejected
        with self.assertRaises(ValidationError):
            ScenarioCandidate(
                **_minimal_valid_scenario_kwargs(
                    financial_effect=FinancialEffect(
                        effect_type="recurring_income",
                        currency_code="GBP",
                        cost_status="research_pending",
                        basis_note="Recurring salary.",
                    ),
                    duration="one_time",
                    recurring_effect=RecurringEffect(applies_to_future_months=False),
                )
            )

        # 2. one_time_expense + applies_to_future_months=True rejected
        with self.assertRaises(ValidationError):
            ScenarioCandidate(
                **_minimal_valid_scenario_kwargs(
                    duration="multi_month",
                    recurring_effect=RecurringEffect(applies_to_future_months=True),
                )
            )

        # 3. Valid non-financial scenario remains accepted
        nf = ScenarioCandidate(
            **_minimal_valid_scenario_kwargs(
                financial_effect=FinancialEffect(
                    effect_type="non_financial",
                    currency_code="GBP",
                    cost_status="not_applicable",
                    basis_note="Pure administrative event.",
                ),
                duration="ongoing",
                recurring_effect=RecurringEffect(applies_to_future_months=False),
            )
        )
        self.assertEqual(nf.financial_effect.effect_type, "non_financial")

        # 4. percentage_change without percentage_base rejected
        with self.assertRaises(ValidationError):
            FinancialEffect(
                effect_type="percentage_change",
                currency_code="CAD",
                cost_status="verified_official",
                percentage_delta=13.0,
                basis_note="Missing base.",
            )

        # 5. non-percentage effect with stray percentage_delta rejected
        with self.assertRaises(ValidationError):
            FinancialEffect(
                effect_type="non_financial",
                currency_code="USD",
                cost_status="not_applicable",
                percentage_delta=0.0,
                basis_note="Stray percentage.",
            )

        # 6. TriggerSpec rejects min_month > max_month, invalid calendar_month, and overlapping flags
        with self.assertRaises(ValidationError):
            TriggerSpec(min_month=8, max_month=3)
        with self.assertRaises(ValidationError):
            TriggerSpec(calendar_months=[13])
        with self.assertRaises(ValidationError):
            TriggerSpec(required_flags=["enrolled_student"], excluded_flags=["enrolled_student"])

        # 7. Self-dependency and contradictory prerequisite + exclusion rejected
        with self.assertRaises(ValidationError):
            ScenarioCandidate(**_minimal_valid_scenario_kwargs(prerequisite_ids=["uk_man_test_valid"]))
        with self.assertRaises(ValidationError):
            ScenarioCandidate(
                **_minimal_valid_scenario_kwargs(
                    prerequisite_ids=["uk_man_01_evisa_share_code_delay"],
                    mutually_exclusive_with=["uk_man_01_evisa_share_code_delay"],
                )
            )

        # 8. Choice self-follow-up rejected
        with self.assertRaises(ValidationError):
            ScenarioCandidate(
                **_minimal_valid_scenario_kwargs(
                    available_choices=[
                        ScenarioChoice(
                            id="A",
                            label="Self loop",
                            summary="Loops back to self.",
                            financial_effect_type="non_financial",
                            stress_direction="neutral",
                            follow_up_ids=["uk_man_test_valid"],
                        ),
                        ScenarioChoice(
                            id="B",
                            label="Exit",
                            summary="No follow up.",
                            financial_effect_type="non_financial",
                            stress_direction="neutral",
                        ),
                    ]
                )
            )

        # 9. Registry validator rejects unknown choice follow_up_id
        bad_ref = ScenarioCandidate(
            **_minimal_valid_scenario_kwargs(
                available_choices=[
                    ScenarioChoice(
                        id="A",
                        label="Bad follow-up",
                        summary="Points to nonexistent scenario.",
                        financial_effect_type="non_financial",
                        stress_direction="neutral",
                        follow_up_ids=["nonexistent_scenario_id"],
                    ),
                    ScenarioChoice(
                        id="B",
                        label="Exit",
                        summary="No follow up.",
                        financial_effect_type="non_financial",
                        stress_direction="neutral",
                    ),
                ]
            )
        )
        with self.assertRaises(ValueError):
            validate_scenario_registry([bad_ref])

    def test_legacy_trigger_migration_preserves_semantics_and_rejects_unknown(self) -> None:
        t1 = build_trigger_spec(["month_1_to_3", "private_flat_lease"])
        self.assertEqual((t1.min_month, t1.max_month), (1, 3))
        self.assertEqual(t1.required_flags, ["has_private_tenancy"])

        t2 = build_trigger_spec(["november_to_february", "non_bills_included_flat"])
        self.assertEqual(t2.calendar_months, [11, 12, 1, 2])
        self.assertEqual(t2.required_flags, ["tenant_pays_utilities"])

        with self.assertRaises(ValueError):
            build_trigger_spec(["unmapped_mystery_trigger"])

    def test_eight_corrected_source_references_are_topic_relevant(self) -> None:
        expected_domains = {
            "ca_tor_06_subzero_winter_gear_and_heating": ("torontohydro.com", "official"),
            "ca_tor_12_winter_isolation_and_community": ("settlement.org", "secondary"),
            "us_hou_12_suburban_isolation_vs_alief_community": ("houstontx.gov", "official"),
            "ae_dxb_12_fast_paced_expat_burnout": ("u.ae/en/information-and-services/health-and-fitness/mental-health", "official"),
            "au_syd_10_sydney_cost_of_groceries_and_power": ("energymadeeasy.gov.au", "official"),
            "au_syd_12_distance_homesickness_sydney": ("study.nsw.gov.au", "official"),
            "rw_kgl_12_umuganda_and_cultural_adaptation": ("rgb.rw", "official"),
            "rw_kgl_15_kigali_fellowship_or_tuition_grant": ("hec.gov.rw", "official"),
        }
        for sid, (substr, expected_tier) in expected_domains.items():
            scenario = SCENARIOS_BY_ID[sid]
            self.assertTrue(
                any(substr in r.url and r.source_tier == expected_tier for r in scenario.source_references),
                f"{sid} missing corrected {expected_tier} source containing {substr!r}",
            )

    def test_no_duplicate_or_near_duplicate_titles(self) -> None:
        seen_norm_titles = set()
        token_sets = []
        for s in ALL_SCENARIOS:
            norm = re.sub(r"[^a-z0-9 ]+", "", s.title.lower()).strip()
            self.assertNotIn(norm, seen_norm_titles, f"Duplicate scenario title: {s.title}")
            seen_norm_titles.add(norm)

            tokens = {t for t in norm.split() if len(t) > 3}
            for prev_id, prev_dest, prev_tokens in token_sets:
                if prev_dest == s.destination_id and tokens and prev_tokens:
                    overlap = len(tokens & prev_tokens) / max(len(tokens | prev_tokens), 1)
                    self.assertLess(
                        overlap,
                        0.75,
                        f"Near-duplicate titles within {s.destination_id}: {prev_id} vs {s.id}",
                    )
            token_sets.append((s.id, s.destination_id, tokens))


if __name__ == "__main__":
    unittest.main()
