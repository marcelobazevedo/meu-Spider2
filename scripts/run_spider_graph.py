import os
import sys
import argparse
import time
from pathlib import Path
from datetime import datetime, timezone
from typing import List, Dict, Any

# Root setup
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from eval_utils import load_json, load_jsonl, write_json
from scripts.spider_graph.graph import create_spider_graph
from scripts.spider_graph.state import SpiderState
from scripts.spider_graph.tools import retrieve_cached_sql_for_question, log_cache_hit_event

# Tentativa de importação das libs novas
try:
    from langchain_ollama import ChatOllama
    from langchain_core.messages import HumanMessage, SystemMessage
except ImportError:
    print("Erro: Dependências do LangChain/LangGraph não encontradas. Execute 'uv sync'.")
    sys.exit(1)

def run_agent_for_task(task: Dict[str, Any], config: Dict[str, Any], output_dir: Path):
    """
    Executa o Grafo de Estados para uma tarefa específica.
    """
    task_id = task["task_id"]
    task_dir = output_dir / task_id
    task_dir.mkdir(parents=True, exist_ok=True)
    
    # 1. Configurar Model Client único (global)
    model_cfg = config.get("model", {})
    model_client = ChatOllama(
        model=model_cfg.get("name", "ministral-3:14b"),
        temperature=model_cfg.get("temperature", 0.0),
        base_url=model_cfg.get("base_url", "http://localhost:11434"),
        timeout=float(model_cfg.get("timeout", 60)),
    )
    
    # 2. Criar o Grafo
    app = create_spider_graph(config, model_client)

    # Cache-first: se houver SQL validado para pergunta similar, evita inferência desnecessária.
    agent_cfg = config.get("agent", {})
    learning_mode = bool(agent_cfg.get("learning_mode", False))
    if bool(agent_cfg.get("cache_first", True)) and not learning_mode:
        cached_sql = retrieve_cached_sql_for_question(
            config=config,
            question=task.get("question", ""),
            min_similarity=float(agent_cfg.get("cache_similarity_threshold", 0.55)),
        )
        if cached_sql:
            if bool(agent_cfg.get("cache_write_on_hit", True)):
                try:
                    log_cache_hit_event(
                        config=config,
                        task_id=task_id,
                        question=task.get("question", ""),
                        cached_sql=cached_sql,
                    )
                except Exception:
                    pass
            status = {
                "task_id": task_id,
                "status": "completed_cache",
                "generation_time_seconds": 0.0,
                "final_sql": cached_sql,
                "steps_taken": 0,
                "learning_mode": learning_mode,
            }
            write_json(task_dir / "status.json", status)
            (task_dir / task.get("output_artifact", f"{task_id}.sql")).write_text(cached_sql, encoding="utf-8")
            return
    
    # 3. Carregar System Prompt
    prompt_path = Path(ROOT) / "prompts" / "spider_graph_system_prompt.txt"
    if not prompt_path.exists():
        system_content = f"Você é o Spider-Graph Agent. Resolva: {task['question']}"
    else:
        system_content = prompt_path.read_text(encoding="utf-8")
    
    # 4. Preparar o Estado Inicial
    model_timeout_seconds = float(config.get("model", {}).get("timeout", 30))

    initial_state: SpiderState = {
        "messages": [
            SystemMessage(content=system_content),
            HumanMessage(content=f"QUESTÃO: {task['question']}\nTABELAS: {task.get('tables', [])}\nSubmeta o resultado usando 'submit_artifact'.")
        ],
        "task_id": task_id,
        "question": task["question"],
        "tables": task.get("tables", ["measure", "farm", "kpi", "lote"]),
        "output_artifact": task.get("output_artifact", f"{task_id}.sql"),
        "schema_context": "",
        "sampled_data": "",
        "few_shot_context": "",
        "schema_linking_plan": "",
        "persistent_learnings": [],
        "current_step": 0,
        "max_steps": config.get("agent", {}).get("max_steps", 10),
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
    
    # 5. Executar o Grafo
    print(f"--- Executando Spider-Graph para {task_id} ---")
    start_time = time.perf_counter()
    
    # Invocação do Grafo (LangGraph lida com o loop internamente via edges)
    recursion_limit = (initial_state["max_steps"] * 5) + 30
    final_result = app.invoke(initial_state, config={"recursion_limit": recursion_limit})
    
    duration = round(time.perf_counter() - start_time, 4)
    
    # 5. Salvar Resultados e Logs
    status = {
        "task_id": task_id,
        "status": "completed" if final_result.get("final_sql") else "failed",
        "generation_time_seconds": duration,
        "final_sql": final_result.get("final_sql"),
        "steps_taken": final_result.get("current_step")
    }
    write_json(task_dir / "status.json", status)
    
    # Salvar Trace de Diálogo
    trace_path = task_dir / "trace.txt"
    with open(trace_path, "w", encoding="utf-8") as f:
        for i, msg in enumerate(final_result.get("messages", [])):
            role = type(msg).__name__
            content = msg.content
            f.write(f"--- Message {i} ({role}) ---\n{content}\n\n")
    
    if final_result.get("final_sql"):
        (task_dir / task["output_artifact"]).write_text(final_result["final_sql"], encoding="utf-8")
        print(f">> Sucesso! SQL salvo em {task['output_artifact']}")
    else:
        print(f">> Falha ao gerar SQL final.")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="config.json")
    parser.add_argument("--tasks", default="tasks/agent_tasks.jsonl")
    parser.add_argument("--output-dir", default="predictions/run_spider_graph")
    args = parser.parse_args()
    
    config = load_json(args.config)
    tasks = load_jsonl(args.tasks)
    output_dir = Path(args.output_dir)
    
    for task in tasks:
        if task.get("mode") == "agent":
            run_agent_for_task(task, config, output_dir)

if __name__ == "__main__":
    main()
