"""Roda todos os cenários e imprime uma tabela de KPIs.

Uso:
    python main.py                # todos os cenários
    python main.py demanda-alta   # um cenário específico
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

from logistics_simulation import SCENARIOS, run_simulation  # noqa: E402


def main(argv: list[str]) -> int:
    keys = argv or list(SCENARIOS)
    unknown = [k for k in keys if k not in SCENARIOS]
    if unknown:
        print(f"Cenário(s) desconhecido(s): {', '.join(unknown)}")
        print(f"Disponíveis: {', '.join(SCENARIOS)}")
        return 2

    print("Logistics Simulation Lab — dados sintéticos, horizonte de 90 dias\n")
    header = (
        f"{'Cenário':<42} {'Fill rate':>10} {'Ruptura':>8} "
        f"{'Est. médio':>11} {'Custo total (R$)':>17}"
    )
    print(header)
    print("-" * len(header))
    for key in keys:
        kpis = run_simulation(SCENARIOS[key]).kpis()
        print(
            f"{kpis['cenario']:<42} {kpis['fill_rate_pct']:>9.2f}% "
            f"{kpis['dias_com_ruptura']:>6} d {kpis['estoque_medio']:>11.1f} "
            f"{kpis['custo_total_brl']:>17,.2f}"
        )
    print(
        "\nFill rate = demanda atendida no horizonte. "
        "Custo total = transporte + estoque + penalidade de ruptura."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
