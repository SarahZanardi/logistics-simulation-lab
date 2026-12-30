"""Simulação discreta de um centro de distribuição (dados sintéticos).

Modelo diário: pedidos chegam, são atendidos pelo estoque e despachados
respeitando a capacidade da frota. Quando o estoque cai abaixo do ponto de
ressuprimento, uma ordem de compra é emitida e chega após o lead time do
fornecedor. Pedidos não atendidos viram backlog (ruptura) e podem ser
atendidos nos dias seguintes.
"""

from __future__ import annotations

import random
import statistics
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Scenario:
    """Parâmetros de um cenário de simulação."""

    name: str
    days: int = 90
    initial_stock: int = 1600
    reorder_point: int = 900
    order_quantity: int = 1500
    supplier_lead_time_days: int = 5
    mean_daily_orders: float = 42.0
    mean_units_per_order: float = 6.0
    fleet_capacity_units_per_day: int = 360
    cost_per_shipment_brl: float = 38.0
    holding_cost_per_unit_day_brl: float = 0.04
    stockout_penalty_per_unit_brl: float = 2.50
    seed: int = 42


@dataclass
class DayRecord:
    day: int
    orders: int
    demanded_units: int
    shipped_units: int
    backlog_units: int
    stock_end_of_day: int
    replenishment_arrived: int


@dataclass
class SimulationResult:
    scenario: Scenario
    records: list[DayRecord] = field(default_factory=list)

    @property
    def total_demanded(self) -> int:
        return sum(r.demanded_units for r in self.records)

    @property
    def total_shipped(self) -> int:
        return sum(r.shipped_units for r in self.records)

    @property
    def fill_rate(self) -> float:
        """Fração da demanda atendida no horizonte simulado."""
        return self.total_shipped / self.total_demanded if self.total_demanded else 1.0

    @property
    def stockout_days(self) -> int:
        return sum(1 for r in self.records if r.backlog_units > 0)

    @property
    def avg_stock(self) -> float:
        return statistics.mean(r.stock_end_of_day for r in self.records)

    @property
    def transport_cost_brl(self) -> float:
        # Aproximação: um embarque por pedido atendido no dia.
        shipments = sum(
            min(r.orders, r.shipped_units) for r in self.records if r.shipped_units
        )
        return shipments * self.scenario.cost_per_shipment_brl

    @property
    def holding_cost_brl(self) -> float:
        return sum(
            r.stock_end_of_day * self.scenario.holding_cost_per_unit_day_brl
            for r in self.records
        )

    @property
    def stockout_cost_brl(self) -> float:
        return sum(
            r.backlog_units * self.scenario.stockout_penalty_per_unit_brl
            for r in self.records
        )

    @property
    def total_cost_brl(self) -> float:
        return self.transport_cost_brl + self.holding_cost_brl + self.stockout_cost_brl

    def kpis(self) -> dict[str, float | int | str]:
        return {
            "cenario": self.scenario.name,
            "demanda_unidades": self.total_demanded,
            "expedido_unidades": self.total_shipped,
            "fill_rate_pct": round(self.fill_rate * 100, 2),
            "dias_com_ruptura": self.stockout_days,
            "estoque_medio": round(self.avg_stock, 1),
            "backlog_final": self.records[-1].backlog_units if self.records else 0,
            "custo_transporte_brl": round(self.transport_cost_brl, 2),
            "custo_estoque_brl": round(self.holding_cost_brl, 2),
            "custo_ruptura_brl": round(self.stockout_cost_brl, 2),
            "custo_total_brl": round(self.total_cost_brl, 2),
        }


def _poisson(rng: random.Random, mean: float) -> int:
    """Amostra Poisson simples (algoritmo de Knuth) usando só a stdlib."""
    import math

    limit = math.exp(-mean)
    k, p = 0, 1.0
    while True:
        p *= rng.random()
        if p <= limit:
            return k
        k += 1


def run_simulation(scenario: Scenario) -> SimulationResult:
    rng = random.Random(scenario.seed)
    stock = scenario.initial_stock
    backlog = 0
    pending: dict[int, int] = {}  # dia de chegada -> unidades
    result = SimulationResult(scenario=scenario)

    for day in range(1, scenario.days + 1):
        arrived = pending.pop(day, 0)
        stock += arrived

        orders = _poisson(rng, scenario.mean_daily_orders)
        demanded = sum(
            max(1, round(rng.gauss(scenario.mean_units_per_order, 2.0)))
            for _ in range(orders)
        )
        need = demanded + backlog
        shipped = min(need, stock, scenario.fleet_capacity_units_per_day)
        stock -= shipped
        backlog = need - shipped

        # Ressuprimento pela posição de estoque (estoque - backlog + trânsito).
        inventory_position = stock - backlog + sum(pending.values())
        if inventory_position <= scenario.reorder_point:
            arrival_day = day + scenario.supplier_lead_time_days
            pending[arrival_day] = pending.get(arrival_day, 0) + scenario.order_quantity

        result.records.append(
            DayRecord(
                day=day,
                orders=orders,
                demanded_units=demanded,
                shipped_units=shipped,
                backlog_units=backlog,
                stock_end_of_day=stock,
                replenishment_arrived=arrived,
            )
        )
    return result
