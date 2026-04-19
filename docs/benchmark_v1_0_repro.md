# Reprodução do Benchmark v1.0

## Pré-requisitos

- Docker com o container `meu-spider2-postgres` ativo.
- Ollama ativo com modelos locais:
  - `ministral-3:14b`
  - `qwen3:14b`
- Dependências Python via `uv`.

## Execução completa

```bash
./run_benchmark_v1_0.sh
```

## Artefatos principais

- Manifesto congelado: `manifests/benchmark_v1_0.json`
- Leaderboard interno: `results/benchmark_v1_0_leaderboard.json`
- Leaderboard por categoria de erro: `results/benchmark_error_leaderboard.json`
- Checkpoint semanal: `results/weekly_checkpoint_v1_0.json`

## Execução manual (etapas)

```bash
uv run python -B scripts/generate_benchmark_tasks.py
uv run python scripts/generate_agent_tasks.py
uv run python scripts/create_task_splits.py --protocol manifests/protocol_v1.json
cat sql/phase2_schema_extensions.sql | docker exec -i meu-spider2-postgres psql -U postgres -d meu_spider2 -v ON_ERROR_STOP=1 -f -
uv run python scripts/export_gold.py --config config.json --tasks tasks/tasks.jsonl
uv run python scripts/freeze_benchmark_v1_0.py
uv run python scripts/build_error_leaderboard.py
uv run python scripts/build_benchmark_v1_0_leaderboard.py
uv run python scripts/build_weekly_checkpoint_v1_0.py
```
