#!/bin/bash

# Script para gerar benchark_tasks.jsonl
# Uso: ./cria_tasks.sh [N|all]

LIMIT=${1:-"all"}

echo "--- Iniciando Geração de Tarefas ---"
echo "Limite: $LIMIT"

uv run python scripts/generate_benchmark_tasks.py --limit "$LIMIT"

echo "--- Fim da Geração ---"
