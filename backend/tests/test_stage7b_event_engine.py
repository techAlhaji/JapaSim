from __future__ import annotations

import sys
import unittest
from pathlib import Path
from unittest.mock import patch

BACKEND_DIR = Path(__file__).resolve().parents[1]
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from agent import engine
from agent.event_engine import (
    apply_active_recurring_effects,
    compute_percentage_amount,
    is_scenario_eligible,
    materialize_scenario_event,
    register_choice_consequences,
    select_scenarios_for_month,
)
from agent.schemas import (
    ActiveRecurringEffect,
    ChoiceOption,
    ShockEvent,
    StartSimulationRequest,
    StepSimulationRequest,
)
from data.currencies import round_currency_amount
from data.realism_schemas import (
    FinancialEffect,
    RecurringEffect,
    ScenarioCandidate,
    ScenarioChoice,
    SourceReference,
    StressEffect,
    TriggerSpec,
)
from data.scenarios import SCENARIOS_BY_ID


def _make_test_candidate(
    sid: str,
    *,
    dest: str = "manchester",
    country: str = "GB",
    currency: str = "GBP",
    category: str = "financial",
    pathways=None,
    severity: str = "moderate",
    min_month: int = 1,
    max_month: int = 12,
    calendar_months=None,
    required_flags=None,
    excluded_flags=None,
    prerequisite_ids=None,
    mutually_exclusive_with=None,
    max_occurrences: int = 1,
    effect_type: str = "one_time_expense",
    cost_status: str = "research_pending",
    duration: str = "one_time",
    recurring_future: bool = False,
    recurring_months=None,
    follow_ups=None,
) -> ScenarioCandidate:
    return ScenarioCandidate(
        id=sid,
        country_code=country,
        destination_id=dest,
        title=f"Scenario {sid}",
        description=f"Detailed test description for scenario {sid} meeting minimum length.",
        category=category,  # type: ignore[arg-type]
        affected_pathways=pathways or ["student", "job_hunter", "relocating_with_job"],
        likelihood_class="common",
        severity=severity,  # type: ignore[arg-type]
        trigger_conditions=TriggerSpec(
            min_month=min_month,
            max_month=max_month,
            calendar_months=calendar_months or [],
            required_flags=required_flags or [],
            excluded_flags=excluded_flags or [],
        ),
        financial_effect=FinancialEffect(
            effect_type=effect_type,  # type: ignore[arg-type]
            currency_code=currency,
            cost_status=cost_status,  # type: ignore[arg-type]
            basis_note="Deterministic test scenario basis note.",
        ),
        stress_effect=StressEffect(direction="increase", intensity="moderate", note="Test stress."),
        recurring_effect=RecurringEffect(
            applies_to_future_months=recurring_future,
            months_affected=recurring_months,
            description="Recurring test effect." if recurring_future else None,
        ),
        duration=duration,  # type: ignore[arg-type]
        max_occurrences=max_occurrences,
        prerequisite_ids=prerequisite_ids or [],
        mutually_exclusive_with=mutually_exclusive_with or [],
        available_choices=[
            ScenarioChoice(
                id="A",
                label="Take Action",
                summary="Resolve with primary trade-off.",
                financial_effect_type=effect_type,  # type: ignore[arg-type]
                stress_direction="decrease",
            ),
            ScenarioChoice(
                id="B",
                label="Hold Steady",
                summary="Preserve cash with zero financial change.",
                financial_effect_type="non_financial",
                stress_direction="increase",
            ),
        ],
        follow_up_conditions=follow_ups or [],
        regional_qualification="Test regional qualification.",
        source_references=[
            SourceReference(
                authority="GOV.UK",
                title="Test Official Reference",
                url="https://www.gov.uk/test",
                verified_at="2026-12-14",
            )
        ],
        last_verified_at="2026-12-14",
    )


class TestStage7BScheduling(unittest.TestCase):
    def test_multiple_events_scheduled_deterministically_with_seed_repeatability(self) -> None:
        req = StartSimulationRequest(
            destination="manchester",
            starting_naira=20_000_000,
            pathway="student",
            simulation_seed=424242,
            max_events_per_month=2,
        )
        run1 = engine.start_simulation(req).state
        run2 = engine.start_simulation(req).state

        self.assertEqual(len(run1.month_events), 2)
        self.assertEqual([e.event_id for e in run1.month_events], [e.event_id for e in run2.month_events])
        self.assertEqual(run1.balance_local, run2.balance_local)
        self.assertEqual(run1.current_event.event_id, run1.month_events[0].event_id)
        # No duplicate event IDs in the same month
        self.assertEqual(len({e.event_id for e in run1.month_events}), 2)

    def test_quiet_month_with_zero_events_settles_cleanly(self) -> None:
        req = StartSimulationRequest(
            destination="manchester",
            starting_naira=22_000_000,
            pathway="student",
            max_events_per_month=0,
        )
        start_state = engine.start_simulation(req).state
        self.assertEqual(start_state.month_events, [])
        self.assertIsNone(start_state.current_event)

        expected_balance = round_currency_amount(
            start_state.balance_local + (start_state.monthly_income_local - start_state.monthly_burn_local),
            "GBP",
        )
        after = engine.step_simulation(StepSimulationRequest(state=start_state, choice_id="A")).state
        self.assertEqual(after.month, 2)
        self.assertEqual(after.balance_local, expected_balance)
        self.assertEqual(after.history[-1].event_title, "Quiet Month — Routine Living")

    def test_eligibility_enforces_destination_pathway_months_flags_prereqs_exclusions_and_max_occ(self) -> None:
        c_student = _make_test_candidate(
            "uk_t_student",
            pathways=["student"],
            min_month=2,
            max_month=4,
            calendar_months=[3, 4],
            required_flags=["enrolled_student"],
            excluded_flags=["graduated"],
            prerequisite_ids=["uk_t_prereq"],
            mutually_exclusive_with=["uk_t_mutex"],
            max_occurrences=1,
        )
        base = dict(
            destination_id="manchester",
            pathway="student",
            month=3,
            calendar_month=3,
            active_flags={"enrolled_student"},
            resolved_event_ids={"uk_t_prereq"},
            event_occurrences={},
            already_scheduled_ids=set(),
        )
        self.assertTrue(is_scenario_eligible(c_student, **base))
        # Wrong destination
        self.assertFalse(is_scenario_eligible(c_student, **{**base, "destination_id": "toronto"}))
        # Wrong pathway
        self.assertFalse(is_scenario_eligible(c_student, **{**base, "pathway": "job_hunter"}))
        # Outside month range
        self.assertFalse(is_scenario_eligible(c_student, **{**base, "month": 1}))
        # Outside calendar months
        self.assertFalse(is_scenario_eligible(c_student, **{**base, "calendar_month": 8}))
        # Missing required flag
        self.assertFalse(is_scenario_eligible(c_student, **{**base, "active_flags": set()}))
        # Excluded flag present
        self.assertFalse(
            is_scenario_eligible(c_student, **{**base, "active_flags": {"enrolled_student", "graduated"}})
        )
        # Missing prerequisite
        self.assertFalse(is_scenario_eligible(c_student, **{**base, "resolved_event_ids": set()}))
        # Mutually exclusive already resolved
        self.assertFalse(
            is_scenario_eligible(c_student, **{**base, "resolved_event_ids": {"uk_t_prereq", "uk_t_mutex"}})
        )
        # Max occurrences reached
        self.assertFalse(
            is_scenario_eligible(c_student, **{**base, "event_occurrences": {"uk_t_student": 1}})
        )
        # Already scheduled in same month
        self.assertFalse(
            is_scenario_eligible(c_student, **{**base, "already_scheduled_ids": {"uk_t_student"}})
        )

    def test_severity_cap_prevents_multiple_critical_events_in_one_month(self) -> None:
        state = engine.start_simulation(
            StartSimulationRequest(destination="manchester", starting_naira=25_000_000, pathway="student")
        ).state
        crit1 = _make_test_candidate("uk_crit_1", severity="critical", category="financial")
        crit2 = _make_test_candidate("uk_crit_2", severity="critical", category="administrative")
        mod1 = _make_test_candidate("uk_mod_1", severity="moderate", category="social_personal")

        chosen = select_scenarios_for_month(state, candidates=[crit1, crit2, mod1], max_events=3)
        criticals = [s for s in chosen if s.severity == "critical"]
        self.assertEqual(len(criticals), 1)
        self.assertEqual(len(chosen), 2)  # 1 critical + 1 moderate


class TestStage7BFinancialsAndPrecision(unittest.TestCase):
    def test_multi_event_month_does_not_double_count_fixed_rent_or_burn(self) -> None:
        state = engine.start_simulation(
            StartSimulationRequest(
                destination="manchester",
                starting_naira=25_000_000,
                pathway="student",
                simulation_seed=101,
                max_events_per_month=2,
            )
        ).state
        self.assertEqual(len(state.month_events), 2)
        e1_cost = state.month_events[0].choices[0].cost_delta
        e2_cost = state.month_events[1].choices[0].cost_delta
        opening_bal = state.balance_local

        # Step 1 (Event 1 of 2): stays in Month 1, deducts ONLY e1_cost (no fixed burn yet)
        mid = engine.step_simulation(StepSimulationRequest(state=state, choice_id="A")).state
        self.assertEqual(mid.month, 1)
        self.assertEqual(mid.current_event_index, 1)
        self.assertEqual(mid.balance_local, round_currency_amount(opening_bal + e1_cost, "GBP"))
        self.assertEqual(mid.drain_by_category.get("Rent & Housing", 0.0), 0.0)

        # Step 2 (Event 2 of 2): settles Month 1 fixed income/burn ONCE and advances to Month 2
        end = engine.step_simulation(StepSimulationRequest(state=mid, choice_id="A")).state
        self.assertEqual(end.month, 2)
        expected_end = round_currency_amount(
            opening_bal + e1_cost + e2_cost + (end.monthly_income_local - end.monthly_burn_local),
            "GBP",
        )
        self.assertEqual(end.balance_local, expected_end)
        # Exactly 1 month of Manchester rent (£650), never 2
        self.assertEqual(end.drain_by_category["Rent & Housing"], 650.0)

    def test_temporary_recurring_effects_start_next_month_and_expire_cleanly(self) -> None:
        state = engine.start_simulation(
            StartSimulationRequest(
                destination="manchester",
                starting_naira=25_000_000,
                pathway="student",
                max_events_per_month=0,
            )
        ).state
        state.active_recurring_effects = [
            ActiveRecurringEffect(
                id="rec_temp_exp",
                source_event_id="uk_man_05_winter_energy_cap_spike",
                label="Winter Heating",
                effect_type="recurring_expense",
                amount_local=150.0,
                start_month=2,
                end_month=3,
            ),
            ActiveRecurringEffect(
                id="rec_temp_inc",
                source_event_id="uk_man_15_university_hardship_or_merit_bursary",
                label="Campus Assistant",
                effect_type="recurring_income",
                amount_local=200.0,
                start_month=2,
                end_month=2,
            ),
        ]

        # Month 1: neither effect started yet (non-retroactive)
        inc1, exp1, _ = apply_active_recurring_effects(state)
        self.assertEqual((inc1, exp1), (0.0, 0.0))

        # Month 2: both active
        state.month = 2
        inc2, exp2, recs2 = apply_active_recurring_effects(state)
        self.assertEqual((inc2, exp2), (200.0, 150.0))
        self.assertEqual(len(recs2), 2)

        # Month 3: income expired, expense still active
        state.month = 3
        inc3, exp3, recs3 = apply_active_recurring_effects(state)
        self.assertEqual((inc3, exp3), (0.0, 150.0))
        self.assertEqual(len(recs3), 1)

        # Month 4: both expired
        state.month = 4
        inc4, exp4, recs4 = apply_active_recurring_effects(state)
        self.assertEqual((inc4, exp4), (0.0, 0.0))
        self.assertEqual(len(recs4), 0)

    def test_percentage_calculations_use_every_supported_percentage_base(self) -> None:
        state = engine.start_simulation(
            StartSimulationRequest(destination="toronto", starting_naira=25_000_000, pathway="relocating_with_job")
        ).state
        self.assertEqual(
            compute_percentage_amount(10.0, "gross_monthly_income", state),
            round_currency_amount(state.monthly_income_local * 0.10, "CAD"),
        )
        self.assertEqual(
            compute_percentage_amount(10.0, "net_monthly_income", state),
            round_currency_amount(state.monthly_income_local * 0.10, "CAD"),
        )
        self.assertEqual(
            compute_percentage_amount(10.0, "monthly_burn", state),
            round_currency_amount(state.monthly_burn_local * 0.10, "CAD"),
        )
        # Taxable spending is now DERIVED from itemized non-rent, non-statutory breakdown items (55% taxable share)
        non_rent = sum(
            v for k, v in state.monthly_breakdown.items()
            if not any(ex in k.lower() for ex in ("rent", "housing", "council tax", "health", "insurance", "statutory", "tax"))
        )
        self.assertEqual(
            compute_percentage_amount(13.0, "taxable_spending", state),
            round_currency_amount(non_rent * 0.55 * 0.13, "CAD"),
        )
        self.assertEqual(
            compute_percentage_amount(5.0, "upfront_costs", state),
            round_currency_amount(state.upfront_cost_local * 0.05, "CAD"),
        )
        # Explicit transfer input is used verbatim; otherwise a clearly bounded 20%-of-burn estimate
        self.assertEqual(
            compute_percentage_amount(4.0, "fx_transfer_amount", state, explicit_transfer_amount=1000.0),
            round_currency_amount(1000.0 * 0.04, "CAD"),
        )
        self.assertEqual(
            compute_percentage_amount(4.0, "fx_transfer_amount", state),
            round_currency_amount(state.monthly_burn_local * 0.20 * 0.04, "CAD"),
        )

    def test_refundable_deposit_tracked_separately_and_rwf_stays_zero_decimal(self) -> None:
        kigali = engine.start_simulation(
            StartSimulationRequest(
                destination="kigali",
                starting_naira=10_000_000,
                pathway="relocating_with_job",
                simulation_seed=777,
                max_events_per_month=2,
            )
        ).state
        self.assertEqual(kigali.currency_code, "RWF")
        # RWF must be strictly 0-decimal whole numbers
        self.assertEqual(kigali.starting_local, float(int(kigali.starting_local)))
        self.assertEqual(kigali.balance_local, float(int(kigali.balance_local)))
        self.assertEqual(kigali.monthly_burn_local, float(int(kigali.monthly_burn_local)))
        for evt in kigali.month_events:
            for ch in evt.choices:
                self.assertEqual(ch.cost_delta, float(int(ch.cost_delta)))

        # Refundable deposit tracking on DEWA deposit scenario
        dubai = engine.start_simulation(
            StartSimulationRequest(destination="dubai", starting_naira=25_000_000, pathway="relocating_with_job")
        ).state
        dewa_evt = materialize_scenario_event(SCENARIOS_BY_ID["ae_dxb_03_dewa_deposit_and_housing_fee"], dubai)
        self.assertTrue(dewa_evt.choices[0].is_refundable_deposit)
        self.assertEqual(dewa_evt.choices[0].cost_delta, -2000.0)
        register_choice_consequences(dubai, dewa_evt, dewa_evt.choices[0])
        self.assertEqual(dubai.refundable_deposits_local, 2000.0)


class TestStage7BChoicesFollowUpsAndWellbeing(unittest.TestCase):
    def test_choice_flags_follow_ups_circular_and_invalid_reference_guards(self) -> None:
        state = engine.start_simulation(
            StartSimulationRequest(destination="manchester", starting_naira=25_000_000, pathway="relocating_with_job")
        ).state
        evt = ShockEvent(
            event_id="uk_man_03_hmrc_emergency_tax",
            month=1,
            title="Emergency Tax",
            category="Work & Hustle",
            severity="high",
            narrative="Test.",
            agent_brain_context="Test.",
            choices=[
                ChoiceOption(
                    id="A",
                    label="Fix Code",
                    description="Register with HMRC.",
                    cost_delta=0.0,
                    stress_delta=-5,
                    outcome_note="Fixed.",
                    triggers_flag="prior_emergency_tax",
                    follow_up_ids=[
                        "uk_man_13_hmrc_tax_refund",
                        "uk_man_03_hmrc_emergency_tax",  # self-loop ignored
                        "nonexistent_event_id",          # unknown ID ignored
                    ],
                )
            ],
        )
        register_choice_consequences(state, evt, evt.choices[0])
        self.assertIn("prior_emergency_tax", state.state_flags)
        self.assertEqual(state.pending_follow_up_ids, ["uk_man_13_hmrc_tax_refund"])
        self.assertEqual(state.event_occurrences["uk_man_03_hmrc_emergency_tax"], 1)

        # Follow-up becomes eligible in later month once tax_year_end is active
        state.month = 10
        chosen = select_scenarios_for_month(state, max_events=2)
        self.assertIn("uk_man_13_hmrc_tax_refund", [s.id for s in chosen])

    def test_financially_neutral_stress_recovery_and_financial_gain_without_stress_drop(self) -> None:
        state = engine.start_simulation(
            StartSimulationRequest(destination="kigali", starting_naira=12_000_000, pathway="student", max_events_per_month=1)
        ).state
        umuganda = materialize_scenario_event(SCENARIOS_BY_ID["rw_kgl_12_umuganda_and_cultural_adaptation"], state)
        state.month_events = [umuganda]
        state.current_event = umuganda
        state.current_event_index = 0
        prev_stress = state.stress
        # Choice A is non-financial (cost_delta=0) AND reduces stress
        self.assertEqual(umuganda.choices[0].cost_delta, 0.0)
        self.assertLess(umuganda.choices[0].stress_delta, 0)
        after = engine.step_simulation(StepSimulationRequest(state=state, choice_id="A")).state
        self.assertLess(after.stress, prev_stress)

        # Financial gain without automatic stress drop (e.g. stressful overtime shift)
        stressful_gain = ShockEvent(
            event_id="uk_man_08_student_20hr_work_cap",
            month=after.month,
            title="Extra Overtime",
            category="Work & Hustle",
            severity="moderate",
            narrative="Test.",
            agent_brain_context="Test.",
            choices=[
                ChoiceOption(
                    id="A",
                    label="Work Intense Shift",
                    description="Cash up, stress up.",
                    cost_delta=50_000.0,
                    stress_delta=15,
                    outcome_note="Earned extra cash under heavy strain.",
                )
            ],
        )
        after.month_events = [stressful_gain]
        after.current_event = stressful_gain
        after.current_event_index = 0
        s_before = after.stress
        after2 = engine.step_simulation(StepSimulationRequest(state=after, choice_id="A")).state
        self.assertEqual(after2.stress, s_before + 15)


class TestStage7BFullPathwayRegressions(unittest.TestCase):
    def test_all_three_pathways_across_gbp_cad_and_rwf_reconcile_offline(self) -> None:
        runs = [
            ("manchester", 28_000_000, "student", "GBP", 111),
            ("toronto", 38_000_000, "job_hunter", "CAD", 222),
            ("kigali", 15_000_000, "relocating_with_job", "RWF", 333),
        ]
        with patch.object(engine, "_get_genai_client", return_value=None):
            for city_id, naira, pathway, expected_curr, seed in runs:
                with self.subTest(city=city_id, pathway=pathway):
                    state = engine.start_simulation(
                        StartSimulationRequest(
                            destination=city_id,
                            starting_naira=naira,
                            pathway=pathway,
                            simulation_seed=seed,
                            max_events_per_month=2,
                        )
                    ).state
                    self.assertEqual(state.currency_code, expected_curr)
                    self.assertGreaterEqual(len(state.month_events), 1)

                    steps = 0
                    while state.status == "active" and steps < 40:
                        if state.current_event is not None:
                            # Pick lowest-stress option to test long-horizon survival & reconciliation
                            best = min(state.current_event.choices, key=lambda c: c.stress_delta)
                            cid = best.id
                        else:
                            cid = "A"
                        state = engine.step_simulation(
                            StepSimulationRequest(state=state, choice_id=cid)
                        ).state
                        if expected_curr == "RWF":
                            self.assertEqual(state.balance_local, float(int(state.balance_local)))
                        steps += 1

                    self.assertIn(state.status, ("survived", "game_over_broke", "game_over_burnout"))
                    verdict = engine.generate_verdict(state)
                    self.assertEqual(verdict.status, state.status)
                    self.assertEqual(len(verdict.survival_tips), 3)


class TestStage7BAuditCloseoutRegressions(unittest.TestCase):
    def test_audit_7b_h1_no_inverted_choice_penalties(self) -> None:
        # Compliant/frugal choices must never cost MORE than wasteful/delayed choices
        cases = [
            ("dubai", "relocating_with_job", "ae_dxb_10_summer_heat_and_vat_grocery_budget", "recurring_expense_delta"),
            ("houston", "relocating_with_job", "us_hou_08_houston_sales_tax_and_tipping", "recurring_expense_delta"),
            ("dublin", "relocating_with_job", "ie_dub_02_revenue_emergency_tax", "cost_delta"),
            ("sydney", "relocating_with_job", "au_syd_01_tfn_top_rate_withholding", "cost_delta"),
        ]
        for city, pathway, sid, field in cases:
            with self.subTest(sid=sid):
                st = engine.start_simulation(
                    StartSimulationRequest(destination=city, starting_naira=25_000_000, pathway=pathway)
                ).state
                evt = materialize_scenario_event(SCENARIOS_BY_ID[sid], st)
                a_val = getattr(evt.choices[0], field)
                c_val = getattr(evt.choices[2], field)
                if field == "recurring_expense_delta":
                    # Positive = expense added, negative = saving. A must be <= C (frugal <= wasteful).
                    self.assertLessEqual(a_val, c_val, f"{sid}: A={a_val} > C={c_val}")
                else:
                    # cost_delta: negative = cash loss. A must be >= C (smaller loss or 0 vs bigger loss).
                    self.assertGreaterEqual(a_val, c_val, f"{sid}: A={a_val} < C={c_val}")

    def test_audit_7b_h2_baseline_living_costs_not_double_counted_and_savings_reduce_burn(self) -> None:
        # Routine optimization scenarios must not charge extra recurring expenses on frugal options
        for city, pathway, sid in [
            ("manchester", "student", "uk_man_06_bee_network_commute_pass"),
            ("kigali", "relocating_with_job", "rw_kgl_05_kigali_expat_vs_local_rent_pricing"),
            ("kigali", "relocating_with_job", "rw_kgl_06_tap_and_go_and_moto_commute"),
            ("kigali", "relocating_with_job", "rw_kgl_08_imported_groceries_vs_kimironko_market"),
            ("manchester", "student", "uk_man_02_council_tax_student_exemption"),
            ("berlin", "relocating_with_job", "de_ber_05_gkv_health_insurance_setup"),
            ("dublin", "relocating_with_job", "ie_dub_04_paye_prsi_usc_gross_to_net"),
            ("kigali", "relocating_with_job", "rw_kgl_03_rra_paye_and_rssb_deductions"),
        ]:
            st = engine.start_simulation(
                StartSimulationRequest(destination=city, starting_naira=20_000_000, pathway=pathway)
            ).state
            evt = materialize_scenario_event(SCENARIOS_BY_ID[sid], st)
            # Option A must never add a double-counted recurring expense on top of baseline
            self.assertLessEqual(evt.choices[0].recurring_expense_delta, 0.0, sid)

        # Verify recurring savings (negative recurring_expense_delta) lower net outflow in Month 2+
        st = engine.start_simulation(
            StartSimulationRequest(destination="kigali", starting_naira=15_000_000, pathway="relocating_with_job", max_events_per_month=0)
        ).state
        kimironko = materialize_scenario_event(SCENARIOS_BY_ID["rw_kgl_08_imported_groceries_vs_kimironko_market"], st)
        self.assertLess(kimironko.choices[0].recurring_expense_delta, 0.0)
        saving_amt = abs(kimironko.choices[0].recurring_expense_delta)
        st.month_events = [kimironko]
        st.current_event = kimironko
        st.current_event_index = 0
        after_m1 = engine.step_simulation(StepSimulationRequest(state=st, choice_id="A")).state
        self.assertEqual(after_m1.active_recurring_effects[0].effect_type, "recurring_expense_reduction")

        # Next month (quiet) saves `saving_amt` relative to base net flow
        after_m2 = engine.step_simulation(StepSimulationRequest(state=after_m1, choice_id="A")).state
        expected_m2 = round_currency_amount(
            after_m1.balance_local + (after_m1.monthly_income_local - after_m1.monthly_burn_local + saving_amt),
            "RWF",
        )
        self.assertEqual(after_m2.balance_local, expected_m2)

    def test_audit_7b_h3_refundable_deposit_escrow_excluded_from_permanent_drain(self) -> None:
        dubai = engine.start_simulation(
            StartSimulationRequest(destination="dubai", starting_naira=30_000_000, pathway="relocating_with_job", max_events_per_month=0)
        ).state
        dewa_evt = materialize_scenario_event(SCENARIOS_BY_ID["ae_dxb_03_dewa_deposit_and_housing_fee"], dubai)
        dubai.month_events = [dewa_evt]
        dubai.current_event = dewa_evt
        dubai.current_event_index = 0
        opening_bal = dubai.balance_local

        step1 = engine.step_simulation(StepSimulationRequest(state=dubai, choice_id="A")).state
        # Cash decreased by AED 2,000 + net monthly flow, tracked in refundable_deposits_local
        self.assertEqual(step1.refundable_deposits_local, 2000.0)
        self.assertEqual(
            step1.balance_local,
            round_currency_amount(opening_bal + (step1.monthly_income_local - step1.monthly_burn_local) - 2000.0, "AED"),
        )
        # Permanent shock drain MUST NOT include refundable escrow
        self.assertEqual(step1.drain_by_category.get("Shocks: Housing & Bills", 0.0), 0.0)

        # Contrast: non-refundable statutory fee (Dublin IRP EUR 300) IS recorded in permanent drain
        dublin = engine.start_simulation(
            StartSimulationRequest(destination="dublin", starting_naira=30_000_000, pathway="relocating_with_job", max_events_per_month=0)
        ).state
        irp_evt = materialize_scenario_event(SCENARIOS_BY_ID["ie_dub_01_irp_burgh_quay_registration"], dublin)
        dublin.month_events = [irp_evt]
        dublin.current_event = irp_evt
        dublin.current_event_index = 0
        step_ie = engine.step_simulation(StepSimulationRequest(state=dublin, choice_id="A")).state
        self.assertEqual(step_ie.refundable_deposits_local, 0.0)
        self.assertEqual(step_ie.drain_by_category.get("Shocks: Visa & Bureaucracy", 0.0), 300.0)

    def test_audit_7b_h4_verdict_includes_active_and_ignores_expired_recurring_effects(self) -> None:
        base_state = engine.start_simulation(
            StartSimulationRequest(destination="manchester", starting_naira=18_000_000, pathway="student", max_events_per_month=0)
        ).state
        base_state.month = 6
        base_state.status = "survived"
        with patch.object(engine, "_get_genai_client", return_value=None):
            base_verdict = engine.generate_verdict(base_state)

            # Adding an active recurring expense increases recommended buffer
            with_exp = base_state.model_copy(deep=True)
            with_exp.active_recurring_effects = [
                ActiveRecurringEffect(
                    id="exp1",
                    source_event_id="uk_man_05",
                    label="Heating",
                    effect_type="recurring_expense",
                    amount_local=300.0,
                    start_month=5,
                    end_month=8,
                )
            ]
            exp_verdict = engine.generate_verdict(with_exp)
            self.assertGreater(exp_verdict.recommended_extra_naira_buffer, base_verdict.recommended_extra_naira_buffer)

            # Expired (end_month < month) or future (start_month > month) effects do NOT alter buffer
            expired_state = base_state.model_copy(deep=True)
            expired_state.active_recurring_effects = [
                ActiveRecurringEffect(
                    id="exp_old",
                    source_event_id="uk_man_05",
                    label="Expired",
                    effect_type="recurring_expense",
                    amount_local=500.0,
                    start_month=1,
                    end_month=5,
                ),
                ActiveRecurringEffect(
                    id="exp_future",
                    source_event_id="uk_man_05",
                    label="Future",
                    effect_type="recurring_expense",
                    amount_local=500.0,
                    start_month=7,
                    end_month=10,
                ),
            ]
            expired_verdict = engine.generate_verdict(expired_state)
            self.assertEqual(expired_verdict.recommended_extra_naira_buffer, base_verdict.recommended_extra_naira_buffer)

    def test_audit_7b_m1_snapshot_preserves_every_event_in_multi_event_month(self) -> None:
        state = engine.start_simulation(
            StartSimulationRequest(
                destination="manchester",
                starting_naira=28_000_000,
                pathway="student",
                simulation_seed=111,
                max_events_per_month=2,
            )
        ).state
        self.assertEqual(len(state.month_events), 2)
        titles = [e.event_id for e in state.month_events]

        mid = engine.step_simulation(StepSimulationRequest(state=state, choice_id="B")).state
        end_m1 = engine.step_simulation(StepSimulationRequest(state=mid, choice_id="A")).state

        m1_snap = end_m1.history[-1]
        self.assertEqual(m1_snap.month, 1)
        self.assertEqual(len(m1_snap.events), 2)
        self.assertEqual([ev.event_id for ev in m1_snap.events], titles)
        # Round-trip JSON serialization retains full event summaries
        dumped = end_m1.model_dump(mode="json")
        self.assertEqual(len(dumped["history"][-1]["events"]), 2)

    def test_audit_7b_m2_pacing_spreads_events_into_later_months_across_seeds(self) -> None:
        with patch.object(engine, "_get_genai_client", return_value=None):
            for city, naira, pathway, seed in [
                ("manchester", 28_000_000, "student", 111),
                ("toronto", 38_000_000, "job_hunter", 222),
                ("kigali", 15_000_000, "relocating_with_job", 333),
            ]:
                st = engine.start_simulation(
                    StartSimulationRequest(destination=city, starting_naira=naira, pathway=pathway, simulation_seed=seed, max_events_per_month=2)
                ).state
                late_months_with_events = []
                steps = 0
                while st.status == "active" and steps < 30:
                    if st.current_event is not None and st.month >= 5:
                        late_months_with_events.append(st.month)
                    cid = min(st.current_event.choices, key=lambda c: c.stress_delta).id if st.current_event else "A"
                    st = engine.step_simulation(StepSimulationRequest(state=st, choice_id=cid)).state
                    steps += 1
                self.assertGreaterEqual(
                    len(late_months_with_events),
                    3,
                    f"{city} ({pathway}) exhausted events too early: late_months={late_months_with_events}",
                )

    def test_audit_7b_l1_rwf_precision_and_frontend_localized_formatting(self) -> None:
        # 1. Backend _split_fixed_burn respects 0-decimal RWF
        split_rwf = engine._split_fixed_burn({"Utilities": 100001.0}, "RWF")
        self.assertEqual(split_rwf["Rent & Housing"], float(int(split_rwf["Rent & Housing"])))
        self.assertEqual(split_rwf["Utilities, Food & Transit"], float(int(split_rwf["Utilities, Food & Transit"])))

        # 2. Frontend formatLocalizedCurrency & api.ts formatCurrency produce exact locale strings
        #    for dashboard and boarding-pass PNG export (transpiled directly via TypeScript).
        import json, subprocess
        repo_root = BACKEND_DIR.parent
        node_script = r"""
const fs = require("fs");
const path = require("path");
const Module = require("module");
const ts = require(path.resolve("frontend/node_modules/typescript"));

function loadTs(relPath, mocks = {}) {
  const full = path.resolve(relPath);
  const src = fs.readFileSync(full, "utf8");
  const { outputText } = ts.transpileModule(src, {
    compilerOptions: { module: ts.ModuleKind.CommonJS, target: ts.ScriptTarget.ES2020 },
  });
  const m = { exports: {} };
  const customReq = (id) => (id in mocks ? mocks[id] : Module.createRequire(full)(id));
  const fn = new Function("exports", "require", "module", outputText);
  fn(m.exports, customReq, m);
  return m.exports;
}

const currMod = loadTs("frontend/src/lib/currencies.ts");
const apiMod = loadTs("frontend/src/lib/api.ts", { "./currencies": currMod });

console.log(JSON.stringify({
  localized: {
    berlin: currMod.formatLocalizedCurrency(1234.56, "EUR", { destinationId: "berlin" }),
    dublin: currMod.formatLocalizedCurrency(1234.56, "EUR", { destinationId: "dublin" }),
    gbp: currMod.formatLocalizedCurrency(1234.56, "GBP"),
    cad: currMod.formatLocalizedCurrency(1234.56, "CAD"),
    usd: currMod.formatLocalizedCurrency(1234.56, "USD"),
    aed: currMod.formatLocalizedCurrency(1234.5, "AED"),
    aud: currMod.formatLocalizedCurrency(1234.56, "AUD"),
    rwf: currMod.formatLocalizedCurrency(125000.4, "RWF"),
    ngn: currMod.formatLocalizedCurrency(18000000, "NGN", { includeDecimals: false }),
  },
  dashboardApi: {
    berlin: apiMod.formatCurrency(1234.56, "€", false, { currencyCode: "EUR", destinationId: "berlin" }),
    berlinCompact: apiMod.formatCurrency(12500, "€", true, { currencyCode: "EUR", destinationId: "berlin" }),
    dublin: apiMod.formatCurrency(1234.56, "€", false, { currencyCode: "EUR", destinationId: "dublin" }),
    gbp: apiMod.formatCurrency(1234.56, "£", false, { currencyCode: "GBP", destinationId: "manchester" }),
    cad: apiMod.formatCurrency(1234.56, "C$", false, { currencyCode: "CAD", destinationId: "toronto" }),
    usd: apiMod.formatCurrency(1234.56, "$", false, { currencyCode: "USD", destinationId: "houston" }),
    aed: apiMod.formatCurrency(1234.5, "AED ", false, { currencyCode: "AED", destinationId: "dubai" }),
    aud: apiMod.formatCurrency(1234.56, "A$", false, { currencyCode: "AUD", destinationId: "sydney" }),
    rwf: apiMod.formatCurrency(19460878, "RWF ", false, { currencyCode: "RWF", destinationId: "kigali" }),
    rwfFracGuard: apiMod.formatCurrency(125000.4, "RWF ", false, { currencyCode: "RWF", destinationId: "kigali" }),
    ngn: apiMod.formatNaira(18000000, false),
  },
}));
"""
        proc = subprocess.run(
            ["node", "-e", node_script],
            cwd=str(repo_root),
            capture_output=True,
            text=True,
            check=True,
        )
        out = json.loads(proc.stdout)
        loc = out["localized"]
        self.assertEqual(loc["berlin"], "1.234,56 €")
        self.assertEqual(loc["dublin"], "€1,234.56")
        self.assertEqual(loc["gbp"], "£1,234.56")
        self.assertEqual(loc["cad"], "C$1,234.56")
        self.assertEqual(loc["usd"], "$1,234.56")
        self.assertEqual(loc["aed"], "AED 1,234.50")
        self.assertEqual(loc["aud"], "A$1,234.56")
        self.assertEqual(loc["rwf"], "RWF 125,000")
        self.assertEqual(loc["ngn"], "₦18,000,000")

        api = out["dashboardApi"]
        self.assertEqual(api["berlin"], "1.234,56 €")
        self.assertEqual(api["berlinCompact"], "12,5k €")
        self.assertEqual(api["dublin"], "€1,234.56")
        self.assertEqual(api["gbp"], "£1,234.56")
        self.assertEqual(api["cad"], "C$1,234.56")
        self.assertEqual(api["usd"], "$1,234.56")
        self.assertEqual(api["aed"], "AED 1,234.50")
        self.assertEqual(api["aud"], "A$1,234.56")
        self.assertEqual(api["rwf"], "RWF 19,460,878")
        self.assertEqual(api["rwfFracGuard"], "RWF 125,000")
        self.assertEqual(api["ngn"], "₦18,000,000")


if __name__ == "__main__":
    unittest.main()
