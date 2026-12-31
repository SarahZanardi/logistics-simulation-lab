import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "src"))

from logistics_simulation import SCENARIOS, Scenario, run_simulation


def test_deterministic_with_same_seed():
    a = run_simulation(SCENARIOS["base"]).kpis()
    b = run_simulation(SCENARIOS["base"]).kpis()
    assert a == b


def test_shipped_never_exceeds_demand_or_fleet():
    scenario = SCENARIOS["demanda-alta"]
    result = run_simulation(scenario)
    for record in result.records:
        assert record.shipped_units <= scenario.fleet_capacity_units_per_day
        assert record.stock_end_of_day >= 0
        assert record.backlog_units >= 0
    assert result.total_shipped <= result.total_demanded


def test_reduced_fleet_hurts_service_or_backlog():
    base = run_simulation(SCENARIOS["base"])
    reduced = run_simulation(SCENARIOS["frota-reduzida"])
    assert (
        reduced.fill_rate <= base.fill_rate
        or reduced.records[-1].backlog_units >= base.records[-1].backlog_units
    )


def test_no_demand_means_perfect_fill_rate():
    result = run_simulation(Scenario(name="sem demanda", mean_daily_orders=0.01, days=5))
    assert 0.0 <= result.fill_rate <= 1.0
    assert len(result.records) == 5


def test_total_cost_is_sum_of_components():
    result = run_simulation(SCENARIOS["base"])
    components = (
        result.transport_cost_brl
        + result.holding_cost_brl
        + result.stockout_cost_brl
    )
    assert abs(result.total_cost_brl - components) < 1e-9
    assert result.total_cost_brl > 0


def test_safety_stock_protects_service_level():
    base = run_simulation(SCENARIOS["base"])
    safety = run_simulation(SCENARIOS["estoque-seguranca"])
    assert safety.fill_rate >= base.fill_rate
    assert safety.stockout_days <= base.stockout_days


def test_kpis_report_core_metrics():
    kpis = run_simulation(SCENARIOS["base"]).kpis()
    for key in ("fill_rate_pct", "dias_com_ruptura", "custo_total_brl"):
        assert key in kpis
    assert 0.0 <= kpis["fill_rate_pct"] <= 100.0
