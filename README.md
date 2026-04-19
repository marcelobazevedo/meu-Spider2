# meu-Spider2

Benchmark local para PostgreSQL.

## Avaliação

No modo `lite`, a avaliação é local: executa o SQL previsto no Postgres e compara o CSV gerado com o CSV gold usando `table_match`.

Na prática, o projeto faz assim:
1. gera `gold/exec_result/*.csv` e `gold/spider2lite_eval.jsonl`
2. executa cada SQL previsto no Postgres
3. grava `results/<run>/exec_result/*.csv`
4. compara localmente com os golds para calcular `EX`

O modo `agentic` usa o avaliador local `scripts/evaluate_agent.py` (métrica `SR`).
Ele usa um conjunto próprio de tarefas em [agent_tasks.jsonl](/home/marcelo/Development/meu-Spider2/tasks/agent_tasks.jsonl), prepara um workspace por tarefa e avalia artefatos finais como `final_answer.json` e `report.csv`.
No ciclo atual, o avaliador agentic também suporta validações por regra/campo (ex.: enum, regex e não-vazio) via `evaluation.parameters.rules`.
Os avaliadores `lite` e `agentic` também geram taxonomia automática de erro em `error_category` e `error_category_counts`.

## Fluxo padrão

Use `uv run` como padrão em todos os comandos.

## Comandos principais

Subir o banco:

```bash
docker compose up -d
```

Rodar o experimento completo:

```bash
uv run python scripts/run_experiment.py --run-id run_001
```

Rodar com split `dev` usando protocolo:

```bash
uv run python scripts/run_experiment.py \
  --run-id run_dev_001 \
  --task-split dev \
  --protocol manifests/protocol_v1.json
```

Rodar o trilho `agentic`:

```bash
uv run python scripts/run_experiment.py --run-id run_agent_001 --agentic --model ministral-3:14b
```

Gerar tarefas e golds locais:

```bash
uv run python -B scripts/generate_benchmark_tasks.py
uv run python scripts/export_gold.py --config config.json --tasks tasks/tasks.jsonl
```

Aplicar extensões de schema da Fase 2 no banco já existente:

```bash
cat sql/phase2_schema_extensions.sql | docker exec -i meu-spider2-postgres psql -U postgres -d meu_spider2 -v ON_ERROR_STOP=1 -f -
```

Schema/seed versionado do benchmark `v1.0`:

```bash
cat sql/v1_0/apply_v1_0.sql | docker exec -i meu-spider2-postgres psql -U postgres -d meu_spider2 -v ON_ERROR_STOP=1 -f -
```

Gerar splits determinísticos `dev/test`:

```bash
uv run python scripts/create_task_splits.py --protocol manifests/protocol_v1.json
```

Gerar previsões com Ollama:

```bash
uv run python scripts/generate_predictions_ollama.py \
  --config config.json \
  --tasks tasks/tasks.jsonl \
  --output-dir predictions/run_001 \
  --model ministral-3:14b
```

Avaliar previsões no modo `lite`:

```bash
uv run python scripts/evaluate_sql.py \
  --config config.json \
  --tasks tasks/tasks.jsonl \
  --predictions-dir predictions/run_001 \
  --results-dir results/run_001
```

Avaliar previsões no modo `agentic`:

```bash
uv run python scripts/evaluate_agent.py \
  --config config.json \
  --tasks tasks/agent_tasks.jsonl \
  --predictions-dir predictions/run_agent_001 \
  --results-dir results/run_agent_001
```

Mostrar relatório:

```bash
uv run python scripts/report_results.py --results-dir results/run_001
```

Esse comando também grava `error_difficulty_report.json` no diretório da run com o consolidado por dificuldade × categoria de erro.

Gerar leaderboard multi-run por categoria de erro:

```bash
uv run python scripts/build_error_leaderboard.py
```

Saída: `results/benchmark_error_leaderboard.json`
Por padrão considera apenas runs `v1_*` (use `--run-prefix ''` para incluir todas).

Congelar benchmark `v1.0`:

```bash
uv run python scripts/freeze_benchmark_v1_0.py
uv run python scripts/build_benchmark_v1_0_leaderboard.py
```

Saídas:
- `manifests/benchmark_v1_0.json`
- `results/benchmark_v1_0_leaderboard.json`
  
`build_benchmark_v1_0_leaderboard.py` também filtra `v1_*` por padrão.

Rodar a bateria completa:

```bash
./run_all.sh
```

Reprodução `v1.0` (pipeline completo):

```bash
./run_benchmark_v1_0.sh
```

Guia detalhado: `docs/benchmark_v1_0_repro.md`
