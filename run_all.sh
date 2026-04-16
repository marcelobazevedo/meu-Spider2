#!/usr/bin/env bash
set -e

echo "============================================="
echo " Iniciando bateria de experimentos           "
echo " Lite: avaliador local do projeto            "
echo " Agentic: avaliador local do projeto         "
echo "============================================="

echo ">>> Gerando tasks.jsonl e golds locais..."
uv run python -B scripts/generate_benchmark_tasks.py
uv run python scripts/export_gold.py --config config.json --tasks tasks/tasks.jsonl

echo ">>> Iniciando matriz 6-way..."

uv run python scripts/run_experiment.py --run-id run_ministral_zero --model ministral-3:14b --shots zero --skip-docker --skip-gold
uv run python scripts/run_experiment.py --run-id run_ministral_few --model ministral-3:14b --shots few --skip-docker --skip-gold
uv run python scripts/run_experiment.py --run-id run_ministral_agentic --model ministral-3:14b --agentic --skip-docker --skip-gold

uv run python scripts/run_experiment.py --run-id run_qwen_zero --model qwen3:14b --shots zero --skip-docker --skip-gold
uv run python scripts/run_experiment.py --run-id run_qwen_few --model qwen3:14b --shots few --skip-docker --skip-gold
uv run python scripts/run_experiment.py --run-id run_qwen_agentic --model qwen3:14b --agentic --skip-docker --skip-gold

echo "============================================="
echo " Bateria concluída.                         "
echo " Resultados em /results/                    "
echo "============================================="
