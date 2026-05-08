#!/bin/bash
set -e

export UV_CACHE_DIR="${UV_CACHE_DIR:-.uv-cache}"

# Benchmark Universal Runner Wrapper
# Uso:
#   ./benchmark.sh [zero-shot|few-shot|agent|all] [args...]
#   ./benchmark.sh <N> [zero-shot|few-shot|agent|all] [args...]
#     -> executa N iterações completas (por padrão modo "all")

MODE=$1

if [ -z "$MODE" ]; then
    echo "Erro: Modo não especificado."
    echo "Uso: ./benchmark.sh [zero-shot|few-shot|agent|all]"
    exit 1
fi

is_mode() {
    case "$1" in
        zero-shot|few-shot|agent|all) return 0 ;;
        *) return 1 ;;
    esac
}

extract_output_dir() {
    local params=("$@")
    local i=0
    while [ $i -lt ${#params[@]} ]; do
        local arg="${params[$i]}"
        case "$arg" in
            --output-dir)
                i=$((i+1))
                echo "${params[$i]}"
                return 0
                ;;
            --output-dir=*)
                echo "${arg#--output-dir=}"
                return 0
                ;;
        esac
        i=$((i+1))
    done
    echo "predictions"
    return 0
}

# Função para rodar um único modo
run_mode() {
    local mode=$1
    shift
    local extra_args=("$@")
    local run_args=()
    local eval_args=()
    local i=0
    while [ $i -lt ${#extra_args[@]} ]; do
        local arg="${extra_args[$i]}"
        case "$arg" in
            --skip-preflight|--resume)
                run_args+=("$arg")
                ;;
            --output-dir)
                run_args+=("$arg")
                i=$((i+1))
                local outdir="${extra_args[$i]}"
                run_args+=("$outdir")
                eval_args+=("--predictions" "$outdir")
                ;;
            --output-dir=*)
                run_args+=("$arg")
                local outdir="${arg#--output-dir=}"
                eval_args+=("--predictions" "$outdir")
                ;;
            *)
                run_args+=("$arg")
                eval_args+=("$arg")
                ;;
        esac
        i=$((i+1))
    done
    echo "--- Iniciando Benchmark Mode: $mode ---"
    uv run python scripts/run_benchmark.py --mode "$mode" "${run_args[@]}"
    uv run python scripts/evaluate_results.py --mode "$mode" "${eval_args[@]}"
}

if [ "$MODE" == "all" ]; then
    echo "--- Iniciando Benchmark COMPLETO (Todas as abordagens) ---"
    shift
    PARAMS=("$@")
    run_mode "zero-shot" "${PARAMS[@]}"
    run_mode "few-shot" "${PARAMS[@]}"
    run_mode "agent" "${PARAMS[@]}"
    echo "--- Gerando Comparativo Final ---"
    OUTDIR="$(extract_output_dir "${PARAMS[@]}")"
    uv run python scripts/compare_results.py --predictions "$OUTDIR" --output "$OUTDIR/results_comparison.md"
    exit 0
fi

# Novo: primeira entrada numérica => iterações
if [[ "$MODE" =~ ^[0-9]+$ ]]; then
    ITERATIONS="$MODE"
    shift

    RUN_MODE="all"
    if [ $# -gt 0 ] && is_mode "$1"; then
        RUN_MODE="$1"
        shift
    fi

    if [ "$ITERATIONS" -le 0 ]; then
        echo "Erro: número de iterações deve ser maior que zero."
        exit 1
    fi

    echo "--- Executando $ITERATIONS iterações (modo: $RUN_MODE) ---"
    for i in $(seq 1 "$ITERATIONS"); do
        echo "=== Iteração $i/$ITERATIONS ==="
        if [ "$RUN_MODE" == "all" ]; then
            PARAMS=("$@")
            run_mode "zero-shot" "${PARAMS[@]}"
            run_mode "few-shot" "${PARAMS[@]}"
            run_mode "agent" "${PARAMS[@]}"
            echo "--- Gerando Comparativo Final (iteração $i) ---"
            OUTDIR="$(extract_output_dir "${PARAMS[@]}")"
            uv run python scripts/compare_results.py --predictions "$OUTDIR" --output "$OUTDIR/results_comparison.md"
        else
            run_mode "$RUN_MODE" "$@"
        fi
    done
    echo "--- Iterações finalizadas ---"
    exit 0
fi

# Caso seja apenas um modo
shift
run_mode "$MODE" "$@"

echo "--- Benchmark Finalizado ---"
