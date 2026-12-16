from __future__ import annotations

from typing import Dict, List

from data.realism_schemas import ScenarioCandidate
from data.scenarios.berlin_de import BERLIN_DE_SCENARIOS
from data.scenarios.dubai_ae import DUBAI_AE_SCENARIOS
from data.scenarios.dublin_ie import DUBLIN_IE_SCENARIOS
from data.scenarios.global_africa_apac import GLOBAL_AFRICA_APAC_SCENARIOS
from data.scenarios.global_europe_gulf import GLOBAL_EUROPE_GULF_SCENARIOS
from data.scenarios.houston_us import HOUSTON_US_SCENARIOS
from data.scenarios.kigali_rw import KIGALI_RW_SCENARIOS
from data.scenarios.manchester_uk import MANCHESTER_UK_SCENARIOS
from data.scenarios.pathway_exclusives import PATHWAY_EXCLUSIVE_SCENARIOS
from data.scenarios.sydney_au import SYDNEY_AU_SCENARIOS
from data.scenarios.toronto_ca import TORONTO_CA_SCENARIOS
from data.scenarios.world_expansion import WORLD_EXPANSION_SCENARIOS

SCENARIOS_BY_DESTINATION: Dict[str, List[ScenarioCandidate]] = {
    "manchester": MANCHESTER_UK_SCENARIOS + PATHWAY_EXCLUSIVE_SCENARIOS["manchester"],
    "toronto": TORONTO_CA_SCENARIOS + PATHWAY_EXCLUSIVE_SCENARIOS["toronto"],
    "berlin": BERLIN_DE_SCENARIOS + PATHWAY_EXCLUSIVE_SCENARIOS["berlin"],
    "houston": HOUSTON_US_SCENARIOS + PATHWAY_EXCLUSIVE_SCENARIOS["houston"],
    "dubai": DUBAI_AE_SCENARIOS + PATHWAY_EXCLUSIVE_SCENARIOS["dubai"],
    "dublin": DUBLIN_IE_SCENARIOS + PATHWAY_EXCLUSIVE_SCENARIOS["dublin"],
    "sydney": SYDNEY_AU_SCENARIOS + PATHWAY_EXCLUSIVE_SCENARIOS["sydney"],
    "kigali": KIGALI_RW_SCENARIOS + PATHWAY_EXCLUSIVE_SCENARIOS["kigali"],
    "amsterdam": GLOBAL_EUROPE_GULF_SCENARIOS["amsterdam"],
    "paris": GLOBAL_EUROPE_GULF_SCENARIOS["paris"],
    "helsinki": GLOBAL_EUROPE_GULF_SCENARIOS["helsinki"],
    "doha": GLOBAL_EUROPE_GULF_SCENARIOS["doha"],
    "johannesburg": GLOBAL_AFRICA_APAC_SCENARIOS["johannesburg"],
    "nairobi": GLOBAL_AFRICA_APAC_SCENARIOS["nairobi"],
    "singapore": GLOBAL_AFRICA_APAC_SCENARIOS["singapore"],
    "auckland": GLOBAL_AFRICA_APAC_SCENARIOS["auckland"],
    **WORLD_EXPANSION_SCENARIOS,
}

ALL_SCENARIOS: List[ScenarioCandidate] = [
    scenario
    for destination_scenarios in SCENARIOS_BY_DESTINATION.values()
    for scenario in destination_scenarios
]

SCENARIOS_BY_ID: Dict[str, ScenarioCandidate] = {s.id: s for s in ALL_SCENARIOS}


def validate_scenario_registry(scenarios: List[ScenarioCandidate] | None = None) -> None:
    """
    Validate cross-scenario referential integrity across prerequisite_ids,
    mutually_exclusive_with, follow_up_conditions, and choice.follow_up_ids.
    """
    items = ALL_SCENARIOS if scenarios is None else scenarios
    index = {s.id: s for s in items}
    if len(index) != len(items):
        raise ValueError("Duplicate scenario IDs found in scenario registry.")

    for s in items:
        for ref_id in s.prerequisite_ids:
            if ref_id not in index:
                raise ValueError(f"{s.id}: unknown prerequisite_id '{ref_id}'.")
        for ref_id in s.mutually_exclusive_with:
            if ref_id not in index:
                raise ValueError(f"{s.id}: unknown mutually_exclusive_with '{ref_id}'.")
        for ref_id in s.follow_up_conditions:
            if ref_id not in index:
                raise ValueError(f"{s.id}: unknown follow_up_condition '{ref_id}'.")
        for choice in s.available_choices:
            for ref_id in choice.follow_up_ids:
                if ref_id not in index:
                    raise ValueError(
                        f"{s.id} choice '{choice.id}': unknown follow_up_id '{ref_id}'."
                    )


validate_scenario_registry(ALL_SCENARIOS)
