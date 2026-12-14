from __future__ import annotations

from typing import Dict, List

from data.realism_schemas import ScenarioCandidate
from data.scenarios.berlin_de import BERLIN_DE_SCENARIOS
from data.scenarios.dubai_ae import DUBAI_AE_SCENARIOS
from data.scenarios.dublin_ie import DUBLIN_IE_SCENARIOS
from data.scenarios.houston_us import HOUSTON_US_SCENARIOS
from data.scenarios.kigali_rw import KIGALI_RW_SCENARIOS
from data.scenarios.manchester_uk import MANCHESTER_UK_SCENARIOS
from data.scenarios.sydney_au import SYDNEY_AU_SCENARIOS
from data.scenarios.toronto_ca import TORONTO_CA_SCENARIOS

SCENARIOS_BY_DESTINATION: Dict[str, List[ScenarioCandidate]] = {
    "manchester": MANCHESTER_UK_SCENARIOS,
    "toronto": TORONTO_CA_SCENARIOS,
    "berlin": BERLIN_DE_SCENARIOS,
    "houston": HOUSTON_US_SCENARIOS,
    "dubai": DUBAI_AE_SCENARIOS,
    "dublin": DUBLIN_IE_SCENARIOS,
    "sydney": SYDNEY_AU_SCENARIOS,
    "kigali": KIGALI_RW_SCENARIOS,
}

ALL_SCENARIOS: List[ScenarioCandidate] = [
    scenario
    for destination_scenarios in SCENARIOS_BY_DESTINATION.values()
    for scenario in destination_scenarios
]

SCENARIOS_BY_ID: Dict[str, ScenarioCandidate] = {s.id: s for s in ALL_SCENARIOS}
