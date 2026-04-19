#!/usr/bin/env python3
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from eval_utils import load_jsonl


AGENT_TASKS_PATH = os.path.join(ROOT, "tasks", "agent_tasks.jsonl")
LOTS = ["Lote A", "Lote B", "Lote C", "Lote D", "Lote E", "Lote N"]
KPIS = [
    "Producao",
    "DEL",
    "Feed Cost",
    "Consumo",
    "fat",
    "pro",
    "vaca_mastite",
    "Animais",
    "Sobras",
    "Media_Producao",
    "preco_leite",
]
SOURCE_SNAPSHOT = "postgres_local_v1"
REQUIRED_WORKSPACE_DOCS = [
    "context/schema_reference.md",
    "context/kpi_dictionary.md",
    "context/prompt_contract.md",
]


def build_latest_metric_task(task_id, lote_name, kpi_name):
    return {
        "task_id": task_id,
        "mode": "agent",
        "source_snapshot": SOURCE_SNAPSHOT,
        "question": (
            f"Use os documentos do workspace e consultas SQL exploratorias para descobrir o valor mais recente de "
            f"{kpi_name} do {lote_name} na fazenda Parousia. Grave o resultado em final_answer.json com as chaves "
            "metric, lote_name, date_record e value."
        ),
        "tables": ["measure", "lote", "kpi"],
        "workspace_docs": list(REQUIRED_WORKSPACE_DOCS),
        "output_artifact": "final_answer.json",
        "gold_sql": (
            "SELECT "
            f"'latest_{kpi_name.lower().replace(' ', '_')}' AS metric, "
            "l.name AS lote_name, "
            "m.date_record, "
            "ROUND(m.value::numeric, 4) AS value "
            "FROM public.measure m "
            "JOIN public.lote l ON l.id = m.lote_id "
            "JOIN public.kpi k ON k.id = m.id_kpi_mea "
            f"WHERE l.name = '{lote_name}' AND k.name_kpi = '{kpi_name}' "
            "ORDER BY m.date_record DESC "
            "LIMIT 1;"
        ),
        "evaluation": {
            "func": "json_sql_match",
            "parameters": {
                "required_fields": ["metric", "lote_name", "date_record", "value"],
                "numeric_fields": ["value"],
            },
        },
        "difficulty": "medium",
    }


def build_month_delta_task(task_id, lote_name, kpi_name):
    metric_key = f"delta_{kpi_name.lower().replace(' ', '_')}_feb_jan"
    return {
        "task_id": task_id,
        "mode": "agent",
        "source_snapshot": SOURCE_SNAPSHOT,
        "question": (
            f"Use os documentos do workspace e consultas SQL exploratorias para calcular a variacao absoluta entre "
            f"fevereiro e janeiro de 2026 para {kpi_name} do {lote_name}. Grave em final_answer.json com as chaves "
            "metric, lote_name e delta_value."
        ),
        "tables": ["measure", "lote", "kpi"],
        "workspace_docs": list(REQUIRED_WORKSPACE_DOCS),
        "output_artifact": "final_answer.json",
        "gold_sql": (
            "SELECT "
            f"'{metric_key}' AS metric, "
            f"'{lote_name}' AS lote_name, "
            "ROUND((feb_metric_value - jan_metric_value)::numeric, 4) AS delta_value "
            "FROM ("
            "SELECT "
            "ROUND(AVG(CASE WHEN m.date_record >= DATE '2026-01-01' AND m.date_record < DATE '2026-02-01' "
            "THEN m.value END)::numeric, 4) AS jan_metric_value, "
            "ROUND(AVG(CASE WHEN m.date_record >= DATE '2026-02-01' AND m.date_record < DATE '2026-03-01' "
            "THEN m.value END)::numeric, 4) AS feb_metric_value "
            "FROM public.measure m "
            "JOIN public.lote l ON l.id = m.lote_id "
            "JOIN public.kpi k ON k.id = m.id_kpi_mea "
            f"WHERE l.name = '{lote_name}' AND k.name_kpi = '{kpi_name}'"
            ") sub;"
        ),
        "evaluation": {
            "func": "json_sql_match",
            "parameters": {
                "required_fields": ["metric", "lote_name", "delta_value"],
                "numeric_fields": ["delta_value"],
            },
        },
        "difficulty": "hard",
    }


def build_pipeline_task(task_id, lote_name, kpi_name):
    metric_name = f"pipeline_{kpi_name.lower().replace(' ', '_')}_delta"
    return {
        "task_id": task_id,
        "mode": "agent",
        "source_snapshot": SOURCE_SNAPSHOT,
        "question": (
            f"Execute um fluxo em etapas para {kpi_name} do {lote_name}: "
            "1) explore a view mensal para janeiro e fevereiro de 2026; "
            "2) transforme em delta absoluto (fev - jan); "
            "3) valide qualidade média (>= 0.95) na view enriquecida; "
            "4) grave final_answer.json com metric, lote_name, january_value, february_value, delta_value e quality_gate."
        ),
        "tables": ["v_lote_kpi_monthly", "v_measure_enriched", "lote", "kpi"],
        "workspace_docs": list(REQUIRED_WORKSPACE_DOCS),
        "output_artifact": "final_answer.json",
        "gold_sql": (
            "WITH monthly AS ("
            "SELECT month_start, avg_value "
            "FROM public.v_lote_kpi_monthly "
            f"WHERE lote_name = '{lote_name}' AND name_kpi = '{kpi_name}' "
            "AND month_start IN (DATE '2026-01-01', DATE '2026-02-01')"
            "), quality AS ("
            "SELECT ROUND(AVG(v.quality_score)::numeric, 4) AS avg_quality_score "
            "FROM public.v_measure_enriched v "
            "JOIN public.lote l ON l.id = v.lote_id "
            "JOIN public.kpi k ON k.id = v.id_kpi_mea "
            f"WHERE l.name = '{lote_name}' AND k.name_kpi = '{kpi_name}' "
            "AND v.date_record >= DATE '2026-01-01' AND v.date_record < DATE '2026-03-01'"
            ") "
            "SELECT "
            f"'{metric_name}' AS metric, "
            f"'{lote_name}' AS lote_name, "
            "(SELECT avg_value FROM monthly WHERE month_start = DATE '2026-01-01') AS january_value, "
            "(SELECT avg_value FROM monthly WHERE month_start = DATE '2026-02-01') AS february_value, "
            "ROUND(((SELECT avg_value FROM monthly WHERE month_start = DATE '2026-02-01') - "
            "(SELECT avg_value FROM monthly WHERE month_start = DATE '2026-01-01'))::numeric, 4) AS delta_value, "
            "CASE WHEN (SELECT avg_quality_score FROM quality) >= 0.95 THEN 'pass' ELSE 'review' END AS quality_gate;"
        ),
        "evaluation": {
            "func": "json_sql_match",
            "parameters": {
                "required_fields": [
                    "metric",
                    "lote_name",
                    "january_value",
                    "february_value",
                    "delta_value",
                    "quality_gate",
                ],
                "numeric_fields": ["january_value", "february_value", "delta_value"],
                "rules": {
                    "non_empty_fields": ["metric", "lote_name", "quality_gate"],
                    "enum_fields": {"quality_gate": ["pass", "review"]},
                    "regex_fields": {"metric": "^pipeline_[a-z0-9_]+$"},
                },
            },
        },
        "difficulty": "hard",
    }


def ensure_agent_context(task):
    normalized = dict(task)
    normalized["mode"] = "agent"
    normalized["source_snapshot"] = normalized.get("source_snapshot", SOURCE_SNAPSHOT)

    docs = normalized.get("workspace_docs", [])
    ordered_docs = []
    seen_docs = set()
    for doc_path in [*docs, *REQUIRED_WORKSPACE_DOCS]:
        if doc_path not in seen_docs:
            ordered_docs.append(doc_path)
            seen_docs.add(doc_path)
    normalized["workspace_docs"] = ordered_docs

    return normalized


def main():
    existing_tasks = [ensure_agent_context(item) for item in load_jsonl(AGENT_TASKS_PATH)]
    base_tasks = [
        item
        for item in existing_tasks
        if str(item.get("task_id", "")).startswith("agent_")
        and int(str(item["task_id"]).split("_")[1]) <= 6
    ]
    base_tasks = sorted(base_tasks, key=lambda task: task["task_id"])

    if len(base_tasks) != 6:
        raise RuntimeError(f"Expected 6 base tasks, found {len(base_tasks)}")

    generated = list(base_tasks)
    next_id = len(base_tasks) + 1

    for lote_name in LOTS:
        for kpi_name in KPIS:
            task_id = f"agent_{next_id:03d}"
            generated.append(build_latest_metric_task(task_id, lote_name, kpi_name))
            next_id += 1

    extra_pairs = []
    for lote_name in LOTS:
        for kpi_name in ["Producao", "DEL", "Feed Cost", "Consumo"]:
            extra_pairs.append(("delta", lote_name, kpi_name))
    for lote_name in LOTS:
        for kpi_name in ["Producao", "DEL", "Feed Cost", "Consumo"]:
            extra_pairs.append(("pipeline", lote_name, kpi_name))
    for task_kind, lote_name, kpi_name in extra_pairs:
        task_id = f"agent_{next_id:03d}"
        if task_kind == "delta":
            generated.append(build_month_delta_task(task_id, lote_name, kpi_name))
        else:
            generated.append(build_pipeline_task(task_id, lote_name, kpi_name))
        next_id += 1

    assert len(generated) == 120, len(generated)

    with open(AGENT_TASKS_PATH, "w", encoding="utf-8") as handle:
        for item in generated:
            handle.write(json.dumps(item, ensure_ascii=False) + "\n")

    print(f"Wrote {len(generated)} tasks to {AGENT_TASKS_PATH}")


if __name__ == "__main__":
    main()
