import os
import sys
import argparse
import time
import json
import re
import ast
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, Any, Optional, Tuple

# Root setup
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from eval_utils import load_json, load_jsonl, run_sql_to_csv, write_json
from scripts.model_error_analysis import (
    append_runtime_task_event,
    ensure_model_error_analysis_file,
    normalize_context_allowlist,
)
from scripts.spider_graph.graph import create_spider_graph
from scripts.spider_graph.tools import (
    retrieve_cached_sql_for_question,
    log_cache_hit_event,
)
from scripts.fewshot_retrieval import select_few_shot_examples

try:
    from langchain_ollama import ChatOllama
    from langchain_core.messages import HumanMessage, SystemMessage
except ImportError:
    print("Error: Missing dependencies. Run 'uv add langchain-ollama'.")
    sys.exit(1)


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()

ZERO_SHOT_EXAMPLES_PATH = Path(ROOT) / "context" / "zero_shot_examples.md"


def _load_core_tables_from_zero_shot_context() -> list[str]:
    if ZERO_SHOT_EXAMPLES_PATH.exists():
        text = ZERO_SHOT_EXAMPLES_PATH.read_text(encoding="utf-8")
        match = re.search(r"^\s*CORE_TABLES\s*=\s*(\[.*?\])\s*$", text, flags=re.MULTILINE)
        if match:
            try:
                parsed = ast.literal_eval(match.group(1))
                if isinstance(parsed, list):
                    cleaned = [str(item).strip() for item in parsed if str(item).strip()]
                    if cleaned:
                        return cleaned
            except Exception:  # noqa: BLE001
                pass
    return ["measure", "kpi", "lote", "farm", "dado_complementar"]


def resolve_task_tables(task: Dict[str, Any]) -> list[str]:
    tables = task.get("tables") or []
    if isinstance(tables, list) and tables:
        return [str(t).split(".")[-1] for t in tables if str(t).strip()]
    return _load_core_tables_from_zero_shot_context()


def _strip_round_wrappers(sql: str) -> str:
    """
    Remove chamadas ROUND(expr, n) / ROUND(expr) preservando apenas expr.
    """
    text = str(sql or "")
    pattern = re.compile(r"round\s*\(", flags=re.IGNORECASE)
    max_passes = 20
    for _ in range(max_passes):
        m = pattern.search(text)
        if not m:
            break
        open_idx = text.find("(", m.start())
        if open_idx < 0:
            break
        depth = 0
        close_idx = -1
        for i in range(open_idx, len(text)):
            ch = text[i]
            if ch == "(":
                depth += 1
            elif ch == ")":
                depth -= 1
                if depth == 0:
                    close_idx = i
                    break
        if close_idx < 0:
            break
        inner = text[open_idx + 1 : close_idx]
        depth = 0
        split_idx = -1
        for i, ch in enumerate(inner):
            if ch == "(":
                depth += 1
            elif ch == ")":
                depth -= 1
            elif ch == "," and depth == 0:
                split_idx = i
                break
        expr = inner[:split_idx] if split_idx >= 0 else inner
        expr = expr.strip()
        text = text[: m.start()] + expr + text[close_idx + 1 :]
    return text


def extract_sql(content: str) -> str:
    match = re.search(r"```sql\s*\n(.*?)\n```", content, re.DOTALL | re.IGNORECASE)
    if match:
        return _strip_round_wrappers(match.group(1).strip())

    match = re.search(r"(WITH\s+.*?;|SELECT\s+.*?;)", content, re.DOTALL | re.IGNORECASE)
    if match:
        return _strip_round_wrappers(match.group(1).strip())

    return _strip_round_wrappers(content.strip())


def is_sql_candidate(sql: Optional[str]) -> bool:
    if not sql:
        return False
    stripped = sql.strip()
    upper = stripped.upper()
    return upper.startswith("SELECT") or upper.startswith("WITH")


def build_model(config: Dict[str, Any]) -> ChatOllama:
    model_cfg = config.get("model", {})
    return ChatOllama(
        model=model_cfg.get("name", "qwen2.5-coder:32b"),
        temperature=model_cfg.get("temperature", 0.0),
        base_url=model_cfg.get("base_url", "http://localhost:11434"),
        timeout=model_cfg.get("timeout", 60),
        keep_alive=0,
    )


def invoke_with_hard_timeout(
    model: ChatOllama,
    messages: list,
    timeout_seconds: float,
):
    try:
        if hasattr(model, "timeout"):
            try:
                model.timeout = timeout_seconds
            except Exception:  # noqa: BLE001
                pass
        return model.invoke(messages)
    except Exception as exc:  # noqa: BLE001
        msg = str(exc)
        if "timeout" in msg.lower():
            raise RuntimeError(f"LLM timeout after {timeout_seconds:.1f}s") from exc
        raise


def run_preflight(config: Dict[str, Any], mode: str, model: ChatOllama) -> None:
    # 1) SQL execution health (used by validation/evaluation for every mode)
    rc, stderr = run_sql_to_csv(config, "SELECT 1 AS ok;", "/tmp/benchmark_preflight_sql.csv", timeout_seconds=10)
    if rc != 0:
        raise RuntimeError(f"Preflight SQL check failed: {stderr or f'rc={rc}'}")

    # 2) Model connectivity health (used by every generation mode)
    probe = f"Responda apenas SQL: SELECT '{mode}' AS mode_check;"
    model_timeout_seconds = float(config.get("model", {}).get("timeout", 60))
    response = invoke_with_hard_timeout(
        model,
        [HumanMessage(content=probe)],
        timeout_seconds=model_timeout_seconds,
    )
    _ = extract_sql(str(response.content))


def run_zero_shot(task: Dict[str, Any], model: ChatOllama) -> str:
    tables = resolve_task_tables(task)
    zero_shot_context = ""
    if ZERO_SHOT_EXAMPLES_PATH.exists():
        zero_shot_context = ZERO_SHOT_EXAMPLES_PATH.read_text(encoding="utf-8").strip()
    prompt = (
        f"{zero_shot_context}\n\n"
        f"TABELAS CANDIDATAS: {tables}\n"
        f"QUESTÃO: {task['question']}\n"
        "Submeta apenas o SQL puro entre ```sql ... ```."
    )
    timeout_seconds = float(getattr(model, "timeout", 60) or 60)
    response = invoke_with_hard_timeout(
        model,
        [HumanMessage(content=prompt)],
        timeout_seconds=timeout_seconds,
    )
    return extract_sql(str(response.content))


def run_few_shot(
    task: Dict[str, Any],
    model: ChatOllama,
    examples: str,
    strict_mode: bool = False,
    timeout_override: Optional[float] = None,
) -> str:
    tables = resolve_task_tables(task)
    system_prompt = f"Use os exemplos abaixo para resolver a questão:\n\n{examples}"
    question_norm = str(task.get("question", "")).lower()
    kpi_hint = ""
    hint_map = [
        (["media de consumo", "média de consumo", "consumo medio", "consumo por animal"], "consumo_medio"),
        (["consumo total"], "Consumo"),
        (["custo com alimentação", "custo de alimentação"], "Feed Cost"),
        (["gastos com alimentação"], "Total Feed Cost"),
        (["eficiência alimentar", "eficiencia alimentar"], "Feed Efficiency"),
        (["dia em lactação", "dia em lactacao", "dias em lactação", "dias em lactacao"], "DEL"),
        (["casos de mastite", "mastite"], "vaca_mastite"),
        (["preço do leite", "preco do leite", "preço pago por litro"], "preco_leite"),
        (["retorno sobre o investimento", "roi"], "roi"),
        (["margem de lucro"], "iofc_litro_%"),
        (["resultado econômico", "resultado economico"], "IoFC"),
        (["faturamento"], "Receita do Leite"),
        (["produção", "producao"], "Producao"),
    ]
    for terms, canonical in hint_map:
        if any(t in question_norm for t in terms):
            kpi_hint = canonical
            break

    if strict_mode:
        system_prompt += (
            "\n\nREGRAS OBRIGATÓRIAS (few-shot):\n"
            "- Use somente tabelas reais: public.measure, public.farm, public.lote, public.kpi, public.dado_complementar, public.measure_event_history.\n"
            "- Para perguntas de KPI, filtre k.name_kpi com valor canônico exato do dicionário (não use alias semântico).\n"
            "- Não use fallback genérico (ex.: SELECT * ... LIMIT ...).\n"
            "- Para \"mais recente\", inclua ORDER BY data DESC e LIMIT/DISTINCT ON conforme necessário.\n"
            "- Para \"top 3\"/\"3 maiores\", inclua ORDER BY coerente e LIMIT 3.\n"
            "- Para perguntas \"qual\" ou de diferença escalar, retorne exatamente 1 linha (e 1 métrica quando aplicável).\n"
            "- Responda apenas SQL válido PostgreSQL entre ```sql ... ```.\n"
        )
    human_prompt = (
        f"QUESTÃO: {task['question']}\n"
        f"TABELAS: {tables}\n"
        f"{f'SUGESTÃO DE KPI CANÔNICO (se aplicável): {kpi_hint}\\n' if kpi_hint else ''}"
        "Submeta apenas o SQL puro entre ```sql ... ```."
    )
    timeout_seconds = float(timeout_override or getattr(model, "timeout", 60) or 60)
    response = invoke_with_hard_timeout(
        model,
        [
            SystemMessage(content=system_prompt),
            HumanMessage(content=human_prompt),
        ],
        timeout_seconds=timeout_seconds,
    )
    return extract_sql(str(response.content))


def run_agentic(task: Dict[str, Any], config: Dict[str, Any], model: ChatOllama) -> Tuple[Optional[str], Dict[str, Any]]:
    agent_cfg = config.get("agent", {})
    learning_mode = bool(agent_cfg.get("learning_mode", False))
    cache_first = bool(agent_cfg.get("cache_first", True)) and not learning_mode
    cache_write_on_hit = bool(agent_cfg.get("cache_write_on_hit", True))
    cache_similarity = float(agent_cfg.get("cache_similarity_threshold", 0.55))
    if cache_first:
        cached_sql = retrieve_cached_sql_for_question(
            config=config,
            question=task.get("question", ""),
            min_similarity=cache_similarity,
        )
        if is_sql_candidate(cached_sql):
            if cache_write_on_hit:
                try:
                    log_cache_hit_event(
                        config=config,
                        task_id=task.get("task_id", "unknown"),
                        question=task.get("question", ""),
                        cached_sql=cached_sql,
                    )
                except Exception:
                    pass
            return _strip_round_wrappers(cached_sql), {
                "cache_hit": True,
                "validated": True,
                "retry_count": 0,
                "stage_metrics": {},
                "fatal_error": None,
                "last_db_error": None,
                "learning_mode": learning_mode,
            }

    app = create_spider_graph(config, model)
    prompt_path = Path(ROOT) / "prompts" / "spider_graph_system_prompt.txt"
    system_content = prompt_path.read_text(encoding="utf-8") if prompt_path.exists() else "Resolva a tarefa."
    
    max_steps = config.get("agent", {}).get("max_steps", 15)
    # recursion_limit = nós * passos + margem (pipeline: explorer/planner/sql_generator/executor_repair/...)
    recursion_limit = (max_steps * 5) + 30
    
    tables = resolve_task_tables(task)
    model_timeout_seconds = float(config.get("model", {}).get("timeout", 30))
    initial_state = {
        "messages": [
            SystemMessage(content=system_content),
            HumanMessage(content=f"QUESTÃO: {task['question']}\nTABELAS: {tables}\nSubmeta o resultado usando 'submit_artifact'.")
        ],
        "task_id": task["task_id"],
        "question": task["question"],
        "tables": tables,
        "output_artifact": f"{task['task_id']}.sql",
        "schema_context": "",
        "sampled_data": "",
        "few_shot_context": "",
        "schema_linking_plan": "",
        "persistent_learnings": [],
        "current_step": 0,
        "max_steps": max_steps,
        "final_sql": None,
        "finished": False,
        "validated": False,
        "retry_count": 0,
        "retry_hint": "",
        "fatal_error": None,
        "model_timeout_seconds": model_timeout_seconds,
        "candidate_sqls": [],
        "candidate_errors": [],
        "plan_text": "",
        "last_db_error": None,
        "stage_metrics": {},
    }
    
    result = app.invoke(initial_state, config={"recursion_limit": recursion_limit})
    meta = {
        "cache_hit": False,
        "learning_mode": learning_mode,
        "validated": bool(result.get("validated", False)),
        "retry_count": int(result.get("retry_count", 0) or 0),
        "stage_metrics": dict(result.get("stage_metrics") or {}),
        "fatal_error": result.get("fatal_error"),
        "last_db_error": result.get("last_db_error"),
        "retry_hint": result.get("retry_hint"),
        "candidate_errors": list(result.get("candidate_errors") or []),
    }
    return _strip_round_wrappers(result.get("final_sql") or ""), meta


def run_single_task(
    task: Dict[str, Any],
    mode: str,
    config: Dict[str, Any],
    model: ChatOllama,
    few_shot_examples: str,
) -> Tuple[Optional[str], Optional[Exception], Dict[str, Any]]:
    try:
        agent_cfg = config.get("agent", {})
        dynamic_examples = few_shot_examples
        if few_shot_examples:
            dynamic_examples = select_few_shot_examples(
                few_shot_examples,
                task.get("question", ""),
                resolve_task_tables(task),
                top_k=int(agent_cfg.get("few_shot_top_k", 2) or 2),
                max_chars=int(agent_cfg.get("few_shot_max_chars", 2200) or 2200),
                diversity_lambda=float(agent_cfg.get("few_shot_diversity_lambda", 0.7) or 0.7),
                index_path=Path(ROOT) / "context" / "examples_index.jsonl",
            ) or few_shot_examples

        if mode == "zero-shot":
            return run_zero_shot(task, model), None, {}
        if mode == "few-shot":
            return run_few_shot(task, model, dynamic_examples, strict_mode=False), None, {}
        if mode == "agent":
            meta: Dict[str, Any] = {}
            try:
                agent_sql, meta = run_agentic(task, config, model)
                if meta.get("fatal_error"):
                    raise RuntimeError(str(meta.get("fatal_error")))
                if is_sql_candidate(agent_sql):
                    return agent_sql, None, meta
                raise RuntimeError("Agent returned empty/invalid SQL.")
            except Exception as agent_exc:  # noqa: BLE001
                # Fallback opcional para preservar pureza do modo agent quando desejado.
                enable_fallback = bool(agent_cfg.get("fallback_few_shot", False))
                if not enable_fallback:
                    return None, agent_exc, meta

                fallback_timeout = float(agent_cfg.get("fallback_timeout_seconds", 8))
                fallback_sql = run_few_shot(
                    task,
                    model,
                    dynamic_examples,
                    timeout_override=fallback_timeout,
                )
                if is_sql_candidate(fallback_sql):
                    meta["fallback_used"] = True
                    return _strip_round_wrappers(fallback_sql), RuntimeError(
                        f"agent_failed: {agent_exc}; fallback=few-shot"
                    ), meta
                return None, agent_exc, meta
        raise ValueError(f"Unsupported mode: {mode}")
    except Exception as exc:  # noqa: BLE001
        return None, exc, {}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", required=True, choices=["zero-shot", "few-shot", "agent"])
    parser.add_argument("--tasks", default="tasks/benchmark_tasks.jsonl")
    parser.add_argument("--config", default="config.json")
    parser.add_argument("--output-dir", default="predictions")
    parser.add_argument("--resume", action="store_true", help="Pula tarefas que ja possuem <task_id>.sql no output.")
    parser.add_argument("--skip-preflight", action="store_true", help="Desativa checks iniciais de SQL/modelo.")
    args = parser.parse_args()

    config = load_json(args.config)
    error_file = ensure_model_error_analysis_file(config)
    allowlist, _ = normalize_context_allowlist(config)
    print(f"[{args.mode}] Model error analysis file: {error_file}")
    print(f"[{args.mode}] Context allowlist: {allowlist}")
    tasks = load_jsonl(args.tasks)
    
    mode_dir = Path(args.output_dir) / args.mode
    mode_dir.mkdir(parents=True, exist_ok=True)
    
    model = build_model(config)

    if not args.skip_preflight:
        print(f"[{args.mode}] Running preflight checks...")
        try:
            run_preflight(config, args.mode, model)
        except Exception as exc:  # noqa: BLE001
            print(f"[{args.mode}] Preflight failed: {exc}")
            raise SystemExit(2)

    few_shot_examples = ""
    if args.mode in {"few-shot", "agent"}:
        examples_path = Path(ROOT) / "context" / "few_shot_examples.md"
        if examples_path.exists():
            few_shot_examples = examples_path.read_text(encoding="utf-8")

    for task in tasks:
        task_id = task["task_id"]
        task_dir = mode_dir / task_id
        
        # Resume opcional, nunca implícito
        sql_file = task_dir / f"{task_id}.sql"
        if args.resume and sql_file.exists():
            print(f"[{args.mode}] Skipping {task_id} (já concluído)")
            continue
        
        print(f"[{args.mode}] Processing {task_id}...")
        
        start_time = time.perf_counter()
        started_at = now_iso()

        sql, error, meta = run_single_task(task, args.mode, config, model, few_shot_examples)
        if error is not None:
            print(f"Error in {task_id}: {error}")
            
        duration = time.perf_counter() - start_time
        
        task_dir.mkdir(parents=True, exist_ok=True)
        
        # Só salva e considera sucesso se o SQL for candidato válido
        is_success = is_sql_candidate(sql)

        if is_success:
            with open(task_dir / f"{task_id}.sql", "w") as f:
                f.write(str(sql))
                
        status = {
            "task_id": task_id,
            "mode": args.mode,
            "started_at": started_at,
            "finished_at": now_iso(),
            "duration": duration,
            "success": is_success,
            "error_type": type(error).__name__ if error is not None else None,
            "error_message": str(error) if error is not None else None,
            "error": "SQL vazio ou inválido" if (not is_success and error is None) else None,
            "cache_hit": bool(meta.get("cache_hit", False)),
            "fallback_used": bool(meta.get("fallback_used", False)),
            "validated": bool(meta.get("validated", False)),
            "retry_count": int(meta.get("retry_count", 0) or 0),
            "fatal_error": meta.get("fatal_error"),
            "last_db_error": meta.get("last_db_error"),
            "retry_hint": meta.get("retry_hint"),
            "candidate_errors": meta.get("candidate_errors", []),
            "stage_metrics": meta.get("stage_metrics", {}),
        }
        write_json(task_dir / "status.json", status)

        if args.mode in {"few-shot", "agent"} and not is_success:
            try:
                append_runtime_task_event(
                    config=config,
                    mode=args.mode,
                    task_id=task_id,
                    success=is_success,
                    error_message=status.get("error_message") or status.get("error"),
                    meta=meta,
                )
            except Exception:
                pass

if __name__ == "__main__":
    main()
