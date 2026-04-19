# Skill: Execucao do Plano do Benchmark Local

Use esta skill para trabalhar no projeto de benchmark local com foco em PostgreSQL + modelos locais.

## Quando usar

- Sempre que a tarefa envolver evolucao do benchmark (`tasks`, `agent_tasks`, avaliadores, schema, relatorios).
- Sempre que houver risco de desvio de escopo para dependencias externas.

## Regras de ouro

1. Nao usar dependencias de benchmark externo para executar avaliacao.
2. Validar tudo com execucao real no PostgreSQL.
3. Preservar reproducibilidade (comandos, seeds, manifests, logs).
4. Alteracoes devem ser incrementais e auditaveis.

## Fluxo padrao por ciclo

1. Ler `BENCHMARK_PLAN.md` e identificar fase ativa.
2. Escolher 1-3 itens do checklist da fase.
3. Implementar mudancas pequenas e objetivas.
4. Rodar validacao minima:
   - `uv run python scripts/create_task_splits.py --protocol manifests/protocol_v1.json`
   - `uv run python scripts/export_gold.py --config config.json --tasks tasks/tasks.jsonl`
   - `uv run python scripts/evaluate_sql.py --config config.json --tasks tasks/tasks.jsonl --predictions-dir <run> --results-dir <result>`
   - `uv run python scripts/evaluate_agent.py --config config.json --tasks tasks/agent_tasks.jsonl --predictions-dir <run_agent> --results-dir <result_agent>`
5. Registrar resultado no bloco "Registro de progresso" em `BENCHMARK_PLAN.md`.

## Padrao de mudanca de tarefas

- Ao adicionar tarefas `lite`:
  - Garantir SQL gold executavel.
  - Garantir colunas esperadas e coerencia de comparacao.
- Ao adicionar tarefas `agentic`:
  - Definir artefato final claro (`final_answer.json`, `report.csv`, etc.).
  - Definir avaliacao (`json_sql_match`/`csv_sql_match`) e campos obrigatorios.

## Definition of Done por PR/entrega

- [x] Nenhuma dependencia externa nova.
- [x] `lite` e `agentic` executam sem erro estrutural.
- [x] Resultado documentado no `BENCHMARK_PLAN.md`.
- [x] Comandos de reproducao informados.
