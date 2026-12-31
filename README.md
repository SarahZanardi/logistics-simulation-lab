<p align="center">
  <img src="docs/hero.svg" alt="Logistics Simulation Lab — 5 cenários, 90 dias, custo × nível de serviço" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-0B1F3A?style=flat-square&logo=python&logoColor=white" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/depend%C3%AAncias-zero%20(stdlib)-2E9E6B?style=flat-square" alt="Zero dependências">
  <img src="https://img.shields.io/badge/dados-100%25%20sint%C3%A9ticos-C9A227?style=flat-square" alt="Dados sintéticos">
  <img src="https://img.shields.io/badge/cen%C3%A1rios-5%20%C3%97%2090%20dias-12325E?style=flat-square" alt="5 cenários em 90 dias">
</p>

<p align="center">
  <a href="#resultado-principal"><b>Resultado</b></a> ·
  <a href="#rode-em-3-passos"><b>Como rodar</b></a> ·
  <a href="#simulador-3d-do-armazém"><b>Simulador 3D</b></a> ·
  <a href="#english"><b>English</b></a>
</p>

> **Quanto custa não ter estoque — e quanto custa ter estoque demais?**
> Este projeto simula um centro de distribuição em Python (pedidos, estoque, lead time, frota e custos) e compara **5 decisões logísticas** antes de gastar de verdade.

## Resultado principal

> [!IMPORTANT]
> **Estoque de segurança venceu nos dois lados:** foi o único cenário com **100% de fill rate** — e ainda o de **menor custo total (R$ 150.022)**. Neste modelo, imobilizar mais capital em estoque saiu mais barato do que pagar a penalidade da ruptura.

<p align="center">
  <img src="docs/cenarios.svg" alt="Fill rate e custo total dos 5 cenários em 90 dias" width="100%">
</p>

| Cenário | O que muda | Fill rate | Dias c/ ruptura | Custo total |
|---|---|---:|---:|---:|
| **🏆 Estoque de segurança** | **Mais estoque inicial e ponto de ressuprimento maior** | **100,00%** | **0** | **R$ 150.022** |
| Base | Operação normal | 99,97% | 51 | R$ 156.127 |
| Demanda +40% | Pico de pedidos | 97,33% | 87 | R$ 403.470 |
| Frota −35% | Menos capacidade de expedição | 91,49% | 89 | R$ 411.996 |
| Atraso do fornecedor | Lead time de 5 → 12 dias | 91,87% | 84 | R$ 489.890 |

<sub>Execução de 90 dias, dados 100% sintéticos, mesma seed em todos os cenários. Saída completa: [`examples/sample_output.txt`](examples/sample_output.txt).</sub>

**Leitura rápida:** com demanda alta ou frota reduzida, o gargalo é a **expedição** — o estoque sobra, mas o pedido espera. Com atraso do fornecedor, o problema é **ruptura** — falta produto, e é o cenário mais caro de todos.

## Rode em 3 passos

Sem instalar nada — só Python 3.10+ (biblioteca padrão).

```bash
# 1. Clone
git clone https://github.com/SarahZanardi/logistics-simulation-lab.git
cd logistics-simulation-lab

# 2. Rode todos os cenários
python main.py

# 3. Ou um cenário específico
python main.py demanda-alta
```

Cenários disponíveis: `base` · `demanda-alta` · `atraso-fornecedor` · `frota-reduzida` · `estoque-seguranca`

## Simulador 3D do armazém

Quer **ver** a operação em vez de ler números? Abra [`simulator/index.html`](simulator/index.html) no navegador — é um arquivo único, sem instalar nada. Prateleiras, empilhadeiras, docas e caminhões mudam conforme o cenário: troque para *atraso do fornecedor* e veja as prateleiras esvaziarem; volte para *estoque de segurança* e veja o armazém cheio, com 100% de fill rate.

## Como a simulação funciona

A cada dia simulado (horizonte padrão: 90 dias):

1. **Pedidos chegam** — quantidade diária segue distribuição de Poisson; o tamanho de cada pedido varia em torno de uma média.
2. **Estoque atende** — o centro de distribuição expede o que tem, respeitando a **capacidade diária da frota**.
3. **O que falta vira backlog** — pedidos não atendidos (ruptura ou frota cheia) aguardam os dias seguintes.
4. **Ressuprimento automático** — quando a posição de estoque (estoque − backlog + em trânsito) cai abaixo do ponto de ressuprimento, uma ordem de compra é emitida e chega após o **lead time do fornecedor**.
5. **Custos são apurados** — transporte por embarque, custo de manter estoque e penalidade por ruptura.

**KPIs:** fill rate (nível de serviço) · dias com ruptura/backlog · estoque médio (capital parado) · custo total.

## Estrutura do projeto

```
logistics-simulation-lab/
├── main.py                              # CLI: roda os cenários e imprime os KPIs
├── src/logistics_simulation/
│   ├── simulation.py                    # motor da simulação + KPIs
│   └── scenarios.py                     # os 5 cenários comparáveis
├── simulator/index.html                 # visualização 3D interativa do armazém
├── docs/                                # banner e gráfico deste README
├── tests/test_simulation.py             # testes automatizados
└── examples/sample_output.txt           # saída real de referência
```

## Testes

```bash
python -m pytest tests -q
```

Os testes garantem determinismo (mesma seed, mesmo resultado), limites físicos (nunca expedir além da frota ou do estoque) e o comportamento esperado dos cenários.

## Próximos passos

- [ ] Múltiplos produtos/SKUs com curvas ABC
- [ ] Janelas de entrega e roteirização simplificada por região
- [ ] Dashboard com gráficos de estoque e backlog ao longo do tempo
- [ ] Otimização do ponto de ressuprimento por busca em grade

<details>
<summary><b id="english">🇬🇧 English summary</b></summary>

**Logistics Simulation Lab** simulates a distribution center in Python — orders, inventory, supplier lead time, fleet capacity and costs — and compares **5 scenarios over 90 days** (synthetic data, same seed, zero dependencies).

**Key finding:** the safety-stock scenario was the only one with a **100% fill rate** and also the **lowest total cost (R$ 150,022)** — holding more inventory beat paying stockout penalties. Supplier delay (lead time 5 → 12 days) was the most expensive scenario at R$ 489,890.

Run it with `python main.py`, or open [`simulator/index.html`](simulator/index.html) for the interactive 3D warehouse view.

</details>

---

Feito por [Sarah Zanardi](https://github.com/SarahZanardi) — cientista e engenheira de dados.
