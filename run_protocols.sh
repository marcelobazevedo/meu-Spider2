#!/bin/bash
set -e

export UV_CACHE_DIR="${UV_CACHE_DIR:-.uv-cache}"

# Protocolo A: 20 perguntas manuais
# Protocolo B: 50 perguntas sintéticas
#
# Uso:
#   ./run_protocols.sh all
#   ./run_protocols.sh A
#   ./run_protocols.sh B

PROTO="${1:-all}"

run_protocol() {
  local label="$1"
  local tasks_file="$2"
  local out_dir="$3"
  echo "=== Rodando protocolo ${label} ==="
  ./benchmark.sh all --tasks "$tasks_file" --output-dir "$out_dir"
  echo "Relatório comparativo: ${out_dir}/results_comparison.md"
}

case "$PROTO" in
  A|a)
    run_protocol "A (20 manuais)" "tasks/benchmark_tasks_20.jsonl" "predictions_protocol_A"
    ;;
  B|b)
    run_protocol "B (50 sintéticas)" "tasks/benchmark_tasks.jsonl" "predictions_protocol_B"
    ;;
  all)
    run_protocol "A (20 manuais)" "tasks/benchmark_tasks_20.jsonl" "predictions_protocol_A"
    run_protocol "B (50 sintéticas)" "tasks/benchmark_tasks.jsonl" "predictions_protocol_B"
    ;;
  *)
    echo "Uso: ./run_protocols.sh [A|B|all]"
    exit 1
    ;;
esac

