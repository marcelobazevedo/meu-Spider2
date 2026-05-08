import os
import sys
import argparse
import time
import json
import re
from pathlib import Path
from typing import List, Dict, Any

# Root setup
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from eval_utils import load_json, load_jsonl, run_sql_to_csv, table_match, table_match_value_only
from scripts.model_error_analysis import (
    append_model_eval_taxonomy,
    ensure_model_error_analysis_file,
    normalize_context_allowlist,
)

def calculate_levenshtein_distance(s1: str, s2: str) -> float:
    """Calcula a distância de Levenshtein normalizada (0 a 1)."""
    if len(s1) < len(s2):
        return calculate_levenshtein_distance(s2, s1)
    if len(s2) == 0:
        return 1.0 if len(s1) > 0 else 0.0
    
    previous_row = range(len(s2) + 1)
    for i, c1 in enumerate(s1):
        current_row = [i + 1]
        for j, c2 in enumerate(s2):
            insertions = previous_row[j + 1] + 1
            deletions = current_row[j] + 1
            substitutions = previous_row[j] + (c1 != c2)
            current_row.append(min(insertions, deletions, substitutions))
        previous_row = current_row
    
    distance = previous_row[-1]
    return distance / max(len(s1), len(s2), 1)

def normalize_sql(sql: str) -> str:
    """Normalização básica para Exact Match."""
    sql = sql.lower()
    sql = re.sub(r'\s+', ' ', sql)
    return sql.strip().rstrip(';')

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", required=True, choices=["zero-shot", "few-shot", "agent"])
    parser.add_argument("--config", default="config.json")
    parser.add_argument("--tasks", default="tasks/benchmark_tasks.jsonl")
    parser.add_argument("--predictions", default="predictions")
    args = parser.parse_args()

    config = load_json(args.config)
    ensure_model_error_analysis_file(config)
    normalize_context_allowlist(config)
    eval_cfg = config.get("evaluation", {})
    match_mode = str(eval_cfg.get("match_mode", "strict")).strip().lower()
    if match_mode not in {"strict", "relaxed"}:
        match_mode = "strict"
    result_only_mode = bool(eval_cfg.get("result_only_mode", False))
    default_ignore_order = bool(eval_cfg.get("default_ignore_order", False))
    # relaxed: permite tolerância de header/ordem via config, strict: comportamento clássico
    if match_mode == "relaxed":
        allow_header_mismatch_cfg = bool(eval_cfg.get("allow_header_mismatch", True))
        compare_by_index_cfg = bool(eval_cfg.get("compare_by_index_when_header_mismatch", True))
    else:
        allow_header_mismatch_cfg = bool(eval_cfg.get("allow_header_mismatch", False))
        compare_by_index_cfg = bool(eval_cfg.get("compare_by_index_when_header_mismatch", False))

    tasks = load_jsonl(args.tasks)
    pred_root = Path(args.predictions) / args.mode
    
    results = []
    total_tasks = 0
    success_count = 0
    em_count = 0
    exec_count = 0
    exec_value_only_count = 0
    execution_error_count = 0
    total_levenshtein_distance = 0.0
    
    ves_ratios = []
    status_telemetry = {
        "status_count": 0,
        "timeout_count": 0,
        "planner_timeout_count": 0,
        "cache_hit_count": 0,
        "fallback_used_count": 0,
        "validated_count": 0,
        "fatal_error_count": 0,
        "stage_metric_sums": {},
        "stage_metric_counts": {},
    }
    
    gold_dir = Path(ROOT) / "gold"

    for task in tasks:
        task_id = task["task_id"]
        gold_sql = task.get("gold_sql")
        if not gold_sql:
            continue
            
        total_tasks += 1
        pred_dir = pred_root / task_id
        pred_sql_path = pred_dir / f"{task_id}.sql"
        status_path = pred_dir / "status.json"

        task_status = {}
        if status_path.exists():
            try:
                with open(status_path, "r", encoding="utf-8") as sf:
                    task_status = json.load(sf)
            except Exception:
                task_status = {}

        if task_status:
            status_telemetry["status_count"] += 1
            err_msg = str(task_status.get("error_message") or "")
            if "LLM timeout" in err_msg:
                status_telemetry["timeout_count"] += 1
            if "planner_ms" in err_msg:
                status_telemetry["planner_timeout_count"] += 1
            if bool(task_status.get("cache_hit", False)):
                status_telemetry["cache_hit_count"] += 1
            if bool(task_status.get("fallback_used", False)):
                status_telemetry["fallback_used_count"] += 1
            if bool(task_status.get("validated", False)):
                status_telemetry["validated_count"] += 1
            if task_status.get("fatal_error"):
                status_telemetry["fatal_error_count"] += 1

            stage_metrics = task_status.get("stage_metrics") or {}
            if isinstance(stage_metrics, dict):
                for key, val in stage_metrics.items():
                    try:
                        fval = float(val)
                    except Exception:
                        continue
                    status_telemetry["stage_metric_sums"][key] = status_telemetry["stage_metric_sums"].get(key, 0.0) + fval
                    status_telemetry["stage_metric_counts"][key] = status_telemetry["stage_metric_counts"].get(key, 0) + 1
        
        if not pred_sql_path.exists():
            results.append({"task_id": task_id, "status": "missing_prediction"})
            continue
            
        success_count += 1
        pred_sql = pred_sql_path.read_text(encoding="utf-8")
        
        # 1. Exact Match
        if normalize_sql(pred_sql) == normalize_sql(gold_sql):
            em_count += 1
            em_match = 1
        else:
            em_match = 0
            
        # 2. Levenshtein
        lev = calculate_levenshtein_distance(normalize_sql(pred_sql), normalize_sql(gold_sql))
        total_levenshtein_distance += lev
        
        # 3. Execution Accuracy & VES
        # Usa gold_result_path do task (relativo à raiz do projeto)
        gold_result_path = task.get("gold_result_path")
        if gold_result_path:
            gold_csv = Path(ROOT) / gold_result_path
        else:
            # Fallback legado: gold/exec_result/<task_id>.csv
            gold_csv = gold_dir / "exec_result" / f"{task_id}.csv"
        
        pred_csv = pred_dir / f"{task_id}_result.csv"
        
        # Medir tempo da pred
        t0 = time.perf_counter()
        code, stderr = run_sql_to_csv(config, pred_sql, str(pred_csv), config["evaluation"]["default_timeout_seconds"])
        t1 = time.perf_counter()
        pred_time = t1 - t0
        
        exec_match = 0
        exec_value_only_match = 0
        ves = 0.0
        
        if code == 0 and gold_csv.exists():
            ignore_order = task.get("comparison_params", {}).get("ignore_order", default_ignore_order)

            value_only_match = table_match_value_only(
                str(pred_csv),
                str(gold_csv),
                ignore_order=bool(ignore_order),
                tolerance=eval_cfg.get("numeric_tolerance", 0.01),
            )
            exec_value_only_match = value_only_match
            if value_only_match == 1:
                exec_value_only_count += 1

            if result_only_mode:
                match = value_only_match
            else:
                match = table_match(
                    str(pred_csv),
                    str(gold_csv),
                    ignore_order=bool(ignore_order),
                    tolerance=eval_cfg.get("numeric_tolerance", 0.01),
                    allow_header_mismatch=allow_header_mismatch_cfg,
                    compare_by_index_when_header_mismatch=compare_by_index_cfg,
                )
            exec_match = match

            if match == 1:
                exec_count += 1
                t0_g = time.perf_counter()
                run_sql_to_csv(config, gold_sql, "/tmp/gold_temp.csv", config["evaluation"]["default_timeout_seconds"])
                t1_g = time.perf_counter()
                gold_time = t1_g - t0_g
                
                ves = gold_time / max(pred_time, gold_time)
                ves_ratios.append(ves)
        else:
            execution_error_count += 1

        results.append({
            "task_id": task_id,
            "em": em_match,
            "ex": exec_match,
            "ex_value_only": exec_value_only_match,
            "lev": round(lev, 4),
            "ves": round(ves, 4) if exec_match == 1 else 0.0,
            "time": round(pred_time, 4),
            "exec_error": stderr if code != 0 else None,
        })

    # Calcular médias finais
    summary = {
        "mode": args.mode,
        "evaluation_match_mode": match_mode,
        "evaluation_result_only_mode": result_only_mode,
        "total_tasks": total_tasks,
        "success_rate": round(success_count / total_tasks, 4) if total_tasks > 0 else 0,
        "exact_match_accuracy": round(em_count / total_tasks, 4) if total_tasks > 0 else 0,
        "execution_accuracy": round(exec_count / total_tasks, 4) if total_tasks > 0 else 0,
        "execution_accuracy_value_only": round(exec_value_only_count / total_tasks, 4) if total_tasks > 0 else 0,
        "execution_error_rate": round(execution_error_count / total_tasks, 4) if total_tasks > 0 else 0,
        "avg_levenshtein": round(total_levenshtein_distance / total_tasks, 4) if total_tasks > 0 else 0,
        "valid_efficiency_score": round(sum(ves_ratios) / total_tasks, 4) if total_tasks > 0 else 0,
    }
    summary["success_rate_pct"] = round(summary["success_rate"] * 100.0, 2)
    summary["exact_match_accuracy_pct"] = round(summary["exact_match_accuracy"] * 100.0, 2)
    summary["execution_accuracy_pct"] = round(summary["execution_accuracy"] * 100.0, 2)
    summary["execution_accuracy_value_only_pct"] = round(summary["execution_accuracy_value_only"] * 100.0, 2)
    summary["valid_efficiency_score_pct"] = round(summary["valid_efficiency_score"] * 100.0, 2)
    summary["avg_levenshtein_pct"] = round(summary["avg_levenshtein"] * 100.0, 2)

    # Métricas de aprendizado/estabilidade do agente (quando houver status.json por tarefa)
    status_count = status_telemetry["status_count"]
    if status_count > 0:
        avg_stage_metrics = {}
        for key, sum_val in status_telemetry["stage_metric_sums"].items():
            cnt = max(1, int(status_telemetry["stage_metric_counts"].get(key, 1)))
            avg_stage_metrics[f"avg_{key}"] = round(sum_val / cnt, 4)

        summary.update({
            "status_coverage_rate": round(status_count / total_tasks, 4) if total_tasks > 0 else 0,
            "agent_timeout_rate": round(status_telemetry["timeout_count"] / status_count, 4),
            "agent_planner_timeout_rate": round(status_telemetry["planner_timeout_count"] / status_count, 4),
            "agent_cache_hit_rate": round(status_telemetry["cache_hit_count"] / status_count, 4),
            "agent_fallback_rate": round(status_telemetry["fallback_used_count"] / status_count, 4),
            "agent_validated_rate": round(status_telemetry["validated_count"] / status_count, 4),
            "agent_fatal_error_rate": round(status_telemetry["fatal_error_count"] / status_count, 4),
            **avg_stage_metrics,
        })
    
    output_path = Path(args.predictions) / args.mode / "evaluation_report.json"
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump({"summary": summary, "details": results}, f, indent=2)
    taxonomy_path = append_model_eval_taxonomy(
        config=config,
        mode=args.mode,
        summary=summary,
        details=results,
        predictions_root=args.predictions,
    )
        
    print("\n" + "="*30)
    print(f"RESUMO DO BENCHMARK ({args.mode})")
    print("="*30)
    for k, v in summary.items():
        print(f"{k}: {v}")
    print(f"model_error_analysis_taxonomy: {taxonomy_path}")
    print("="*30)

if __name__ == "__main__":
    main()
