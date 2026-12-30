# Logistics Simulation Lab 🚚

> Simulação de um centro de distribuição em Python: pedidos, estoque, lead time, frota e custos — para comparar decisões logísticas com dados antes de gastar de verdade.

Projeto de portfólio com **dados 100% sintéticos**, feito para estudar o trade-off entre nível de serviço e custo em operações logísticas.

## O que a simulação faz

A cada dia simulado (horizonte padrão: 90 dias):

1. **Pedidos chegam** — quantidade diária segue distribuição de Poisson e o tamanho de cada pedido varia em torno de uma média.
2. **Estoque atende** — o centro de distribuição expede o que tem, respeitando a **capacidade diária da frota**.
3. **O que falta vira backlog** — pedidos não atendidos (ruptura ou frota cheia) aguardam os dias seguintes.
4. **Ressuprimento automático** — quando a posição de estoque (estoque − backlog + em trânsito) cai abaixo do ponto de ressuprimento, uma ordem de compra é emitida e chega após o **lead time do fornecedor**.
5. **Custos são apurados** — transporte por embarque, custo de manter estoque e penalidade por ruptura.

## Cenários

| Cenário | O que muda | Pergunta que responde |
|---|---|---|
| `base` | Operação normal | Como a operação se comporta hoje? |
| `demanda-alta` | +40% de pedidos | A frota e o estoque aguentam um pico? |
| `atraso-fornecedor` | Lead time de 5 → 12 dias | Quanto custa depender de um fornecedor lento? |
| `frota-reduzida` | −35% de capacidade de expedição | Qual o impacto de perder veículos? |
| `estoque-seguranca` | Mais estoque inicial e ponto de ressuprimento maior | Vale a pena imobilizar mais capital em estoque? |

## KPIs

- **Fill rate** — % da demanda atendida no horizonte (nível de serviço).
- **Dias com ruptura/backlog** — em quantos dias algo ficou esperando.
- **Estoque médio** — capital parado, em unidades.
- **Custo total** — transporte + manutenção de estoque + penalidade de ruptura (R$).

## Como rodar

Sem dependências externas — só Python 3.10+ (biblioteca padrão).

```bash
git clone https://github.com/SarahZanardi/logistics-simulation-lab.git
cd logistics-simulation-lab

python main.py                # todos os cenários
python main.py demanda-alta   # um cenário específico
```

Saída real de uma execução: [`examples/sample_output.txt`](examples/sample_output.txt).

## Testes

```bash
python -m pytest tests -q
```

Os testes garantem determinismo (mesma seed, mesmo resultado), limites físicos (nunca expedir além da frota ou do estoque) e o comportamento esperado dos cenários.

## Arquitetura

```
logistics-simulation-lab/
├── main.py                              # CLI: roda os cenários e imprime os KPIs
├── src/logistics_simulation/
│   ├── simulation.py                    # motor da simulação + KPIs
│   └── scenarios.py                     # cenários prontos para comparar
├── tests/test_simulation.py             # testes automatizados
└── examples/sample_output.txt           # saída real de referência
```

## Exemplo de leitura dos resultados

No cenário base, o fill rate fica perto de 100%. Com **demanda alta** ou **frota reduzida**, o gargalo passa a ser a expedição — o estoque sobra, mas o pedido espera. Com **atraso do fornecedor**, o problema é ruptura: falta produto. Já o **estoque de segurança** elimina a ruptura e, neste modelo, sai mais barato que pagar penalidade — um bom exemplo de decisão guiada por simulação.

## Simulador 3D do armazém

A visualização 3D interativa do armazém — prateleiras, empilhadeiras, docas e os 5 cenários com KPIs — está em [`simulator/index.html`](simulator/index.html). É um arquivo HTML único: baixe e abra no navegador, sem instalar nada. Troque de cenário para ver o estoque, o fill rate e o custo mudarem.

## Próximos passos

- [ ] Múltiplos produtos/SKUs com curvas ABC
- [ ] Janelas de entrega e roteirização simplificada por região
- [ ] Dashboard com gráficos de estoque e backlog ao longo do tempo
- [ ] Otimização do ponto de ressuprimento por busca em grade

---

Feito por [Sarah Zanardi](https://github.com/SarahZanardi) — cientista e engenheira de dados.
