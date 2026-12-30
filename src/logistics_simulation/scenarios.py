"""Cenários prontos para comparar decisões logísticas."""

from .simulation import Scenario

BASE = Scenario(name="Base")

SCENARIOS: dict[str, Scenario] = {
    "base": BASE,
    "demanda-alta": Scenario(
        name="Demanda alta (+40%)",
        mean_daily_orders=BASE.mean_daily_orders * 1.4,
    ),
    "atraso-fornecedor": Scenario(
        name="Atraso do fornecedor (lead time 12 dias)",
        supplier_lead_time_days=12,
    ),
    "frota-reduzida": Scenario(
        name="Frota reduzida (-35% de capacidade)",
        fleet_capacity_units_per_day=int(BASE.fleet_capacity_units_per_day * 0.65),
    ),
    "estoque-seguranca": Scenario(
        name="Mais estoque de segurança",
        initial_stock=2400,
        reorder_point=1500,
        order_quantity=1800,
    ),
}
