from __future__ import annotations

import re
import sys
import unittest
from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parents[1]
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from data.cities import FEATURED_CITY_MAP
from data.currencies import CURRENCY_BY_CODE, CURRENCY_SPECS, format_currency_amount
from data.scenarios import ALL_SCENARIOS, SCENARIOS_BY_DESTINATION, SCENARIOS_BY_ID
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

    def test_decimal_precision_and_minor_units_accuracy(self) -> None:
        # RWF has 0 decimal precision in ISO 4217 and no circulating centimes
        rwf = CURRENCY_BY_CODE["RWF"]
        self.assertEqual(rwf.decimal_precision, 0)
        self.assertIsNone(rwf.minor_unit_factor)

        for code in ("GBP", "CAD", "EUR", "USD", "AED", "AUD", "NGN"):
            spec = CURRENCY_BY_CODE[code]
            self.assertEqual(spec.decimal_precision, 2, code)
            self.assertEqual(spec.minor_unit_factor, 100, code)
            self.assertIsNotNone(spec.minor_unit, code)

    def test_locale_aware_formatting_for_all_destination_currencies(self) -> None:
        self.assertEqual(format_currency_amount(1234.56, "GBP"), "£1,234.56")
        self.assertEqual(format_currency_amount(1234.56, "CAD"), "C$1,234.56")
        self.assertEqual(format_currency_amount(1234.56, "EUR", destination_id="berlin"), "1.234,56 €")
        self.assertEqual(format_currency_amount(1234.56, "EUR", destination_id="dublin"), "€1,234.56")
        self.assertEqual(format_currency_amount(1234.56, "USD"), "$1,234.56")
        self.assertEqual(format_currency_amount(1234.5, "AED"), "AED 1,234.50")
        self.assertEqual(format_currency_amount(1234.56, "AUD"), "A$1,234.56")
        # RWF must NEVER append fractional decimals
        self.assertEqual(format_currency_amount(125000.4, "RWF"), "RWF 125,000")
        self.assertEqual(format_currency_amount(-45000, "RWF"), "-RWF 45,000")
        self.assertEqual(format_currency_amount(18_000_000, "NGN", include_decimals=False), "₦18,000,000")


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
                if s.financial_effect.currency_code is not None:
                    self.assertEqual(s.financial_effect.currency_code, expected_currency)
                self.assertGreaterEqual(len(s.affected_pathways), 1)
                self.assertGreaterEqual(len(s.source_references), 1)
                for src_ref in s.source_references:
                    self.assertTrue(src_ref.url.startswith("https://"))

    def test_no_fabricated_costs_on_research_pending_or_non_financial_scenarios(self) -> None:
        for s in ALL_SCENARIOS:
            fe = s.financial_effect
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
