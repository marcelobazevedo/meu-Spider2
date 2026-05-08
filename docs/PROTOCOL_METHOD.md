# Protocolo Metodológico (A/B) — NL2SQL local

Este documento formaliza a avaliação para reduzir viés e manter reprodutibilidade.

## Regras duras

1. **Não usar `gold_sql`/`gold_result` para controlar o loop de geração da pergunta-alvo**.
2. **Geração SQL sempre em tabelas base** (`measure`, `kpi`, `lote`, `farm`, `dado_complementar`, `measure_event_history`).
3. **Views podem existir para geração de tarefas e gold offline**, mas **não** podem ser usadas na geração da predição.
4. **Não alterar o dicionário KPI canônico durante a rodada de benchmark**.

## Protocolos

- **Protocolo A (manual)**  
  Tasks: `tasks/benchmark_tasks_20.jsonl`  
  Saída: `predictions_protocol_A/`

- **Protocolo B (sintético)**  
  Tasks: `tasks/benchmark_tasks.jsonl` (50 tasks)  
  Saída: `predictions_protocol_B/`

## Execução

```bash
./run_protocols.sh A
./run_protocols.sh B
./run_protocols.sh all
```

Cada protocolo gera:

- `predictions_protocol_*/<mode>/evaluation_report.json`
- `predictions_protocol_*/results_comparison.md`

## Interpretação recomendada

- Reportar A e B separadamente (não agregar em um único número).
- Priorizar `EX` e `VES` para qualidade prática de resposta.
- Tratar `SR` alto com `EX` baixo como erro semântico (não de execução).

