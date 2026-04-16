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

Rodar o trilho `agentic`:

```bash
uv run python scripts/run_experiment.py --run-id run_agent_001 --agentic --model ministral-3:14b
```

Gerar tarefas e golds locais:

```bash
uv run python -B scripts/generate_benchmark_tasks.py
uv run python scripts/export_gold.py --config config.json --tasks tasks/tasks.jsonl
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

Rodar a bateria completa:

```bash
./run_all.sh
```
