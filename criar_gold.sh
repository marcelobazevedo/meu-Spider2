#!/bin/bash

set -euo pipefail

# Regera os artefatos gold sempre em ./gold (raiz do projeto).
# Antes de gerar, remove todo o conteúdo atual de ./gold.
# Uso:
#   ./criar_gold.sh
#   ./criar_gold.sh tasks/benchmark_tasks.jsonl
#   ./criar_gold.sh tasks/benchmark_tasks.jsonl config.json

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "${ROOT_DIR}"

TASKS_PATH="${1:-tasks/benchmark_tasks.jsonl}"
CONFIG_PATH="${2:-config.json}"
OUTPUT_DIR="gold"

echo "--- Iniciando geração de gold ---"
echo "Tasks:  ${TASKS_PATH}"
echo "Config: ${CONFIG_PATH}"
echo "Saída:  ${OUTPUT_DIR}"

mkdir -p "${OUTPUT_DIR}"
find "${OUTPUT_DIR}" -mindepth 1 -delete

uv run python scripts/export_gold_csv_only.py \
  --config "${CONFIG_PATH}" \
  --tasks "${TASKS_PATH}" \
  --output-dir "${OUTPUT_DIR}"

echo "--- Gold gerado com sucesso ---"
