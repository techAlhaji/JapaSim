from __future__ import annotations

import math
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

from pydantic import ValidationError

BACKEND_DIR = Path(__file__).resolve().parent.parent
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from agent import engine
from agent.schemas import (
    ChoiceOption,
    DestinationProfile,
    ShockEvent,
    SimulationState,
    StartSimulationRequest,
    StepSimulationRequest,
)
from data.cities import (
    FEATURED_CITIES,
    FEATURED_CITY_MAP,
    build_fallback_destination_profile,
)


def _make_controlled_event(
    month: int,
    cost_a: float = -100.0,
    rec_a: float = 0.0,
    stress_a: int = 5,
    cost_b: float = 0.0,
    stress_b: int = 10,
    cost_c: float = 50.0,
    stress_c: int = -10,
    category: str = "Housing & Bills",
) -> ShockEvent:
    return ShockEvent(
        month=month,
        title=f"Deterministic Test Shock M{month}",
        category=category,
        severity="moderate",
        narrative="Controlled fixture event for deterministic financial testing.",
        agent_brain_context="Unit Test Fixture",
        choices=[
            ChoiceOption(
                id="A",
                label="Option A",
                description="Controlled cash/income delta",
                cost_delta=cost_a,
                recurring_income_delta=rec_a,
                stress_delta=stress_a,
                outcome_note="Picked A",
            ),
            ChoiceOption(
                id="B",
                label="Option B",
                description="Neutral cash delta",
                cost_delta=cost_b,
                recurring_income_delta=0.0,
                stress_delta=stress_b,
                outcome_note="Picked B",
            ),
            ChoiceOption(
                id="C",
                label="Option C",
                description="Relief/bonus option",
                cost_delta=cost_c,
                recurring_income_delta=0.0,
                stress_delta=stress_c,
                outcome_note="Picked C",
            ),
        ],
    )


class TestFinancialEngine(unittest.TestCase):
    """Deterministic unit and regression tests for JapaSim's financial engine."""

    def setUp(self) -> None:
        # Ensure tests never make live network/Gemini API calls
        self._client_patcher = patch.object(engine, "_get_genai_client", return_value=None)
        self._client_patcher.start()

    def tearDown(self) -> None:
        self._client_patcher.stop()

    # 1. Currency conversion & initial savings
    def test_currency_conversion_and_initial_savings(self) -> None:
        manchester = FEATURED_CITY_MAP["manchester"]
        req = StartSimulationRequest(
            destination="manchester",
            starting_naira=18_000_000,
            pathway="student",
            language="english",
        )
        turn = engine.start_simulation(req)
        state = turn.state

        expected_starting_local = round(18_000_000 / manchester.fx_rate, 2)
        expected_upfront = round(sum(manchester.upfront_breakdown.values()), 2)
        expected_landing_local = round(expected_starting_local - expected_upfront, 2)
        expected_landing_naira = round(expected_landing_local * manchester.fx_rate, 2)

        self.assertEqual(state.starting_local, expected_starting_local)
        self.assertEqual(state.upfront_cost_local, expected_upfront)
        self.assertEqual(state.balance_local, expected_landing_local)
        self.assertEqual(state.balance_naira, expected_landing_naira)
        self.assertEqual(state.history[0].label, "Landing")
        self.assertEqual(state.history[0].net_delta_local, -expected_upfront)

    # 2. Upfront breakdown total recomputation integrity
    def test_upfront_and_monthly_totals_recompute_from_breakdowns(self) -> None:
        custom = DestinationProfile(
            id="test-city",
            city_name="Testville",
            country="Testland",
            airport_code="TST",
            flag_emoji="🌍",
            currency_code="TST",
            currency_symbol="T$",
            fx_rate=1000.0,
            upfront_cost_local=999_999.0,  # Intentionally mismatched summary field
            upfront_breakdown={"Flight": 500.0, "Deposit": 700.0, "Setup": 300.0},
            monthly_burn_local=888_888.0,  # Intentionally mismatched summary field
            monthly_breakdown={"Rent": 600.0, "Food": 250.0, "Transit": 150.0},
            pathway_income={"student": 500.0, "job_hunter": 400.0, "relocating_with_job": 1800.0},
            visa_notes="Fixture profile",
            is_custom=True,
        )
        req = StartSimulationRequest(
            destination="Testville, Testland",
            starting_naira=10_000_000,
            pathway="student",
            resolved_profile=custom,
        )
        state = engine.start_simulation(req).state

        self.assertEqual(state.upfront_cost_local, 1500.0)
        self.assertEqual(state.monthly_burn_local, 1000.0)
        self.assertEqual(state.starting_local, 10000.0)
        self.assertEqual(state.balance_local, 8500.0)

    # 3. REGRESSION TEST A: No Month-1 rent double-counting across all 8 curated cities
    def test_regression_no_month_one_rent_double_counting_curated_cities(self) -> None:
        forbidden_tokens = ("1st month", "first & last", "first month", "weeks advance")
        for city in FEATURED_CITIES:
            with self.subTest(city=city.id):
                # Upfront breakdown must only contain non-rent-month deposits/bonds & arrival costs
                for label in city.upfront_breakdown.keys():
                    lower = label.lower()
                    for tok in forbidden_tokens:
                        self.assertNotIn(
                            tok,
                            lower,
                            f"Upfront item '{label}' in {city.id} overlaps with Month-1 monthly rent!",
                        )
                # Upfront sum reconciles with upfront_cost_local
                self.assertEqual(
                    city.upfront_cost_local,
                    round(sum(city.upfront_breakdown.values()), 2),
                )
                self.assertEqual(
                    city.monthly_burn_local,
                    round(sum(city.monthly_breakdown.values()), 2),
                )

        # Verify exact Month-1 rent charge in Manchester:
        # Upfront = £720 flight + £800 5-week escrow deposit + £380 setup = £1,900
        # Month 1 deducts £1,190 (which includes £650 rent ONCE, not twice)
        manchester = FEATURED_CITY_MAP["manchester"]
        self.assertEqual(manchester.upfront_cost_local, 1900.0)

        turn = engine.start_simulation(
            StartSimulationRequest(
                destination="manchester",
                starting_naira=18_000_000,
                pathway="student",
            )
        )
        state = turn.state
        state.current_event = _make_controlled_event(month=1, cost_b=0.0, stress_b=0)
        step1 = engine.step_simulation(StepSimulationRequest(state=state, choice_id="B")).state

        # Total Housing drain after Month 1 must equal exactly 1 month of rent (£650)
        self.assertEqual(step1.drain_by_category["Upfront Flight & Deposit"], 1900.0)
        self.assertEqual(step1.drain_by_category["Rent & Housing"], 650.0)

    # 4. Fallback custom destination deposit vs monthly rent separation
    def test_fallback_custom_destination_rent_separation(self) -> None:
        profile = build_fallback_destination_profile("Lisbon, Portugal")
        self.assertEqual(profile.currency_code, "EUR")
        self.assertEqual(
            profile.upfront_cost_local,
            round(sum(profile.upfront_breakdown.values()), 2),
        )
        for label in profile.upfront_breakdown.keys():
            self.assertNotIn("1st month", label.lower())
            self.assertNotIn("first", label.lower())

    # 5. REGRESSION TEST B: Job-hunter income single source of truth (no 0.45 double-haircut)
    def test_regression_job_hunter_income_single_source_of_truth(self) -> None:
        for city in FEATURED_CITIES:
            with self.subTest(city=city.id):
                turn = engine.start_simulation(
                    StartSimulationRequest(
                        destination=city.id,
                        starting_naira=40_000_000,
                        pathway="job_hunter",
                    )
                )
                expected_income = round(city.pathway_income["job_hunter"], 2)
                self.assertEqual(
                    turn.state.monthly_income_local,
                    expected_income,
                    f"Job-hunter income in {city.id} was double-reduced instead of using profile baseline!",
                )
                self.assertEqual(turn.state.stress, 38)

        # Also verify on custom fallback profile
        lisbon = build_fallback_destination_profile("Lisbon, Portugal")
        turn_custom = engine.start_simulation(
            StartSimulationRequest(
                destination="Lisbon, Portugal",
                starting_naira=30_000_000,
                pathway="job_hunter",
                resolved_profile=lisbon,
            )
        )
        self.assertEqual(
            turn_custom.state.monthly_income_local,
            round(lisbon.pathway_income["job_hunter"], 2),
        )

    # 6. Student pathway income & starting stress
    def test_student_pathway_income_and_stress(self) -> None:
        toronto = FEATURED_CITY_MAP["toronto"]
        state = engine.start_simulation(
            StartSimulationRequest(
                destination="toronto",
                starting_naira=25_000_000,
                pathway="student",
            )
        ).state
        self.assertEqual(state.monthly_income_local, toronto.pathway_income["student"])
        self.assertEqual(state.stress, 28)

    # 7. Relocating-with-job pathway income & starting stress
    def test_relocating_with_job_pathway_income_and_stress(self) -> None:
        berlin = FEATURED_CITY_MAP["berlin"]
        state = engine.start_simulation(
            StartSimulationRequest(
                destination="berlin",
                starting_naira=14_000_000,
                pathway="relocating_with_job",
            )
        ).state
        self.assertEqual(state.monthly_income_local, berlin.pathway_income["relocating_with_job"])
        self.assertEqual(state.stress, 32)

    # 8. Negative balance on arrival -> immediate game_over_broke
    def test_arrival_wipeout_below_upfront_costs(self) -> None:
        # Manchester upfront is £1,900 (~₦3.36M); starting with ₦1,500,000 (~£847.94) must wipe out on arrival
        turn = engine.start_simulation(
            StartSimulationRequest(
                destination="manchester",
                starting_naira=1_500_000,
                pathway="student",
            )
        )
        state = turn.state
        self.assertEqual(state.status, "game_over_broke")
        self.assertLessEqual(state.balance_local, 0)
        self.assertIsNone(state.current_event)

        verdict = engine.generate_verdict(state)
        self.assertEqual(verdict.status, "game_over_broke")
        self.assertEqual(verdict.headline, "WIPED OUT ON ARRIVAL")
        self.assertEqual(verdict.months_completed, 0)
        self.assertGreater(verdict.recommended_extra_naira_buffer, 0)

    # 9. Shock-event cash deltas & recurring income modifications
    def test_shock_cash_deltas_and_recurring_income_update(self) -> None:
        state = engine.start_simulation(
            StartSimulationRequest(
                destination="toronto",
                starting_naira=30_000_000,
                pathway="job_hunter",
            )
        ).state
        initial_bal = state.balance_local
        initial_inc = state.monthly_income_local
        burn = state.monthly_burn_local

        # Choice A: -C$250 immediate cost, +C$600/mo permanent income boost, +12 stress
        state.current_event = _make_controlled_event(
            month=1, cost_a=-250.0, rec_a=600.0, stress_a=12, category="Work & Hustle"
        )
        next_state = engine.step_simulation(
            StepSimulationRequest(state=state, choice_id="A")
        ).state

        expected_new_inc = round(initial_inc + 600.0, 2)
        expected_delta = round((expected_new_inc - burn) - 250.0, 2)
        expected_bal = round(initial_bal + expected_delta, 2)

        self.assertEqual(next_state.monthly_income_local, expected_new_inc)
        self.assertEqual(next_state.balance_local, expected_bal)
        self.assertEqual(next_state.balance_naira, round(expected_bal * state.fx_rate, 2))
        self.assertEqual(next_state.stress, 50)  # 38 + 12
        self.assertEqual(next_state.drain_by_category["Shocks: Work & Hustle"], 250.0)

    # 10. Stress clamping, burnout game-over, and insolvency priority
    def test_stress_clamping_burnout_and_insolvency_priority(self) -> None:
        state = engine.start_simulation(
            StartSimulationRequest(
                destination="berlin",
                starting_naira=30_000_000,
                pathway="relocating_with_job",
            )
        ).state

        # Lower clamp at 0
        state.stress = 5
        state.current_event = _make_controlled_event(month=1, cost_c=0.0, stress_c=-20)
        s1 = engine.step_simulation(StepSimulationRequest(state=state, choice_id="C")).state
        self.assertEqual(s1.stress, 0)
        self.assertEqual(s1.status, "active")

        # Upper clamp at 100 -> game_over_burnout while cash is still positive
        s1.stress = 85
        s1.current_event = _make_controlled_event(month=2, cost_a=0.0, stress_a=25)
        s2 = engine.step_simulation(StepSimulationRequest(state=s1, choice_id="A")).state
        self.assertEqual(s2.stress, 100)
        self.assertGreater(s2.balance_local, 0)
        self.assertEqual(s2.status, "game_over_burnout")
        self.assertIsNone(s2.current_event)

        # Simultaneous balance <= 0 and stress >= 100 -> insolvency takes priority
        s1.stress = 90
        s1.balance_local = 50.0
        s1.current_event = _make_controlled_event(month=2, cost_a=-2000.0, stress_a=20)
        s_both = engine.step_simulation(StepSimulationRequest(state=s1, choice_id="A")).state
        self.assertLessEqual(s_both.balance_local, 0)
        self.assertEqual(s_both.stress, 100)
        self.assertEqual(s_both.status, "game_over_broke")

    # 11. Complete 12-month survival run & strict ledger reconciliation
    def test_twelve_month_survival_and_ledger_reconciliation(self) -> None:
        state = engine.start_simulation(
            StartSimulationRequest(
                destination="manchester",
                starting_naira=25_000_000,
                pathway="student",
            )
        ).state

        total_shock_outflow = 0.0
        with patch.object(
            engine,
            "generate_shock_event",
            side_effect=lambda st: _make_controlled_event(
                month=st.month, cost_a=-120.0, stress_a=3, category="Weather & Health"
            ),
        ):
            state.current_event = _make_controlled_event(
                month=1, cost_a=-120.0, stress_a=3, category="Weather & Health"
            )
            for expected_month in range(1, 13):
                self.assertEqual(state.status, "active")
                self.assertEqual(state.month, expected_month)
                total_shock_outflow += 120.0
                state = engine.step_simulation(
                    StepSimulationRequest(state=state, choice_id="A")
                ).state

        self.assertEqual(state.status, "survived")
        self.assertEqual(state.month, 12)
        self.assertIsNone(state.current_event)
        self.assertEqual(len(state.history), 13)  # Landing + M1..M12

        # Exact Ledger Balance Reconciliation: starting_local + sum(net_delta_local) == balance_local
        reconstructed_balance = round(
            state.starting_local + sum(h.net_delta_local for h in state.history), 2
        )
        self.assertAlmostEqual(reconstructed_balance, state.balance_local, places=2)

        # Exact Drain Reconciliation: sum(drain_by_category) == upfront + 12*burn + shock_outflows
        expected_total_drains = round(
            state.upfront_cost_local + (12 * state.monthly_burn_local) + total_shock_outflow,
            2,
        )
        actual_total_drains = round(sum(state.drain_by_category.values()), 2)
        self.assertAlmostEqual(actual_total_drains, expected_total_drains, places=2)

        # Idempotency after termination
        after_extra_step = engine.step_simulation(
            StepSimulationRequest(state=state, choice_id="A")
        ).state
        self.assertEqual(after_extra_step.balance_local, state.balance_local)
        self.assertEqual(len(after_extra_step.history), 13)

    # 12. Verdict reserve buffer: zero when >= 3x burn, ceiling to ₦50k when positive shortfall
    def test_verdict_reserve_buffer_surplus_and_ceiling_rounding(self) -> None:
        state = engine.start_simulation(
            StartSimulationRequest(
                destination="berlin",
                starting_naira=35_000_000,
                pathway="relocating_with_job",
            )
        ).state
        # Simulate completed Month 12 with balance > 3 * monthly_burn
        state.status = "survived"
        state.month = 12
        state.balance_local = round(state.monthly_burn_local * 4.0, 2)
        state.balance_naira = round(state.balance_local * state.fx_rate, 2)
        for m in range(1, 13):
            state.history.append(
                state.history[0].model_copy(update={"month": m, "label": f"M{m}"})
            )

        verdict_surplus = engine.generate_verdict(state)
        self.assertEqual(verdict_surplus.status, "survived")
        self.assertEqual(verdict_surplus.recommended_extra_naira_buffer, 0.0)

        # Now test a tiny shortfall (e.g. €10 below 3-month reserve = ₦14,850) -> must ceil to ₦50,000, NOT ₦0
        state.balance_local = round((state.monthly_burn_local * 3.0) - 10.0, 2)
        state.balance_naira = round(state.balance_local * state.fx_rate, 2)
        verdict_tiny_gap = engine.generate_verdict(state)
        self.assertEqual(verdict_tiny_gap.recommended_extra_naira_buffer, 50_000.0)

        # Verify exact ceiling formula on a larger shortfall (€1,000 short -> ₦1,485,000 -> ceil to ₦1,500,000)
        state.balance_local = round((state.monthly_burn_local * 3.0) - 1000.0, 2)
        verdict_large_gap = engine.generate_verdict(state)
        expected_buf = float(math.ceil((1000.0 * state.fx_rate) / 50_000.0) * 50_000)
        self.assertEqual(verdict_large_gap.recommended_extra_naira_buffer, expected_buf)

    # 13. Pydantic schema mathematical bounds enforcement
    def test_schema_rejects_invalid_fx_and_state_bounds(self) -> None:
        with self.assertRaises(ValidationError):
            DestinationProfile(
                id="bad-fx",
                city_name="Nowhere",
                country="None",
                airport_code="NOW",
                flag_emoji="🌍",
                currency_code="XXX",
                currency_symbol="X",
                fx_rate=0.0,
                upfront_cost_local=100.0,
                upfront_breakdown={},
                monthly_burn_local=100.0,
                monthly_breakdown={},
                pathway_income={},
                visa_notes="",
            )

        valid_state = engine.start_simulation(
            StartSimulationRequest(
                destination="manchester",
                starting_naira=18_000_000,
                pathway="student",
            )
        ).state

        with self.assertRaises(ValidationError):
            SimulationState(**{**valid_state.model_dump(), "month": 13})

        with self.assertRaises(ValidationError):
            SimulationState(**{**valid_state.model_dump(), "stress": 105})


if __name__ == "__main__":
    unittest.main()
