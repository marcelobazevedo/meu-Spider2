#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$ROOT_DIR"

echo "[v1.0] 1/7 Regenerando tarefas..."
uv run python -B scripts/generate_benchmark_tasks.py
uv run python scripts/generate_agent_tasks.py

echo "[v1.0] 2/7 Regenerando splits..."
uv run python scripts/create_task_splits.py --protocol manifests/protocol_v1.json

echo "[v1.0] 3/7 Aplicando extensões de schema..."
cat sql/phase2_schema_extensions.sql | docker exec -i meu-spider2-postgres psql -U postgres -d meu_spider2 -v ON_ERROR_STOP=1 -f -

echo "[v1.0] 4/7 Regenerando gold..."
uv run python scripts/export_gold.py --config config.json --tasks tasks/tasks.jsonl

echo "[v1.0] 5/7 Rodando matriz local (dev)..."
uv run python scripts/run_experiment.py --run-id v1_ministral_zero_dev --task-split dev --protocol manifests/protocol_v1.json --model ministral-3:14b --shots zero --eval-backend local --skip-gold
uv run python scripts/run_experiment.py --run-id v1_ministral_few_dev --task-split dev --protocol manifests/protocol_v1.json --model ministral-3:14b --shots few --eval-backend local --skip-gold
uv run python scripts/run_experiment.py --run-id v1_ministral_agentic_dev --task-split dev --protocol manifests/protocol_v1.json --model ministral-3:14b --agentic --skip-gold
uv run python scripts/run_experiment.py --run-id v1_qwen_zero_dev --task-split dev --protocol manifests/protocol_v1.json --model qwen3:14b --shots zero --eval-backend local --skip-gold
uv run python scripts/run_experiment.py --run-id v1_qwen_few_dev --task-split dev --protocol manifests/protocol_v1.json --model qwen3:14b --shots few --eval-backend local --skip-gold
uv run python scripts/run_experiment.py --run-id v1_qwen_agentic_dev --task-split dev --protocol manifests/protocol_v1.json --model qwen3:14b --agentic --skip-gold

echo "[v1.0] 6/7 Congelando manifesto e leaderboard..."
uv run python scripts/freeze_benchmark_v1_0.py
uv run python scripts/build_error_leaderboard.py
uv run python scripts/build_benchmark_v1_0_leaderboard.py
uv run python scripts/build_weekly_checkpoint_v1_0.py

echo "[v1.0] 7/7 Pronto."
echo "Manifest: manifests/benchmark_v1_0.json"
echo "Leaderboard: results/benchmark_v1_0_leaderboard.json"
