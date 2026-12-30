"""Logistics Simulation Lab — simulação de centro de distribuição."""

from .scenarios import SCENARIOS
from .simulation import Scenario, SimulationResult, run_simulation

__all__ = ["SCENARIOS", "Scenario", "SimulationResult", "run_simulation"]
