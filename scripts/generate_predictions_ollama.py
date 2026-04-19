#!/usr/bin/env python3
import argparse
import json
import os
import re
import sys
import time
from datetime import datetime, timezone
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from eval_utils import load_json, load_jsonl


SCHEMA_MAP = {
    "public.farm": [
        ("id", "integer"),
        ("name", "farm name"),
        ("location", "farm location"),
        ("ideagri", "external identifier"),
    ],
    "public.lote": [
        ("id", "integer"),
        ("name", "lot name"),
        ("type", "lot type"),
    ],
    "public.kpi": [
        ("id", "integer"),
        ("name_kpi", "kpi business name"),
        ("type_kpi", "kpi type"),
        ("type_measure", "measure type"),
        ("id_objective_kpi", "objective id"),
    ],
    "public.measure": [
        ("id", "row id"),
        ("id_kpi_mea", "foreign key to kpi.id"),
        ("lote_id", "foreign key to lote.id"),
        ("farm_id", "foreign key to farm.id"),
        ("date_record", "measurement date"),
        ("value", "measured value"),
    ],
    "public.dado_complementar": [
        ("id", "row id"),
        ("atributo", "attribute name"),
        ("data_ref", "reference date"),
        ("value", "attribute value"),
    ],
    "public.lote_profile": [
        ("lote_id", "foreign key to lote.id"),
        ("profile", "jsonb profile with region, strategy and flags"),
        ("updated_at", "last profile update timestamp"),
    ],
    "public.measure_event_history": [
        ("id", "history row id"),
        ("measure_id", "foreign key to measure.id"),
        ("event_type", "event label like ingested"),
        ("event_at", "event timestamp"),
        ("payload", "jsonb metadata"),
    ],
    "public.v_measure_enriched": [
        ("measure_id", "measure row id"),
        ("id_kpi_mea", "kpi id"),
        ("lote_id", "lot id"),
        ("farm_id", "farm id"),
        ("date_record", "measurement date"),
        ("value", "measurement value"),
        ("region", "region from lote profile"),
        ("capacity_band", "capacity band from lote profile"),
        ("quality_score", "quality score from event payload"),
        ("is_backfill", "backfill flag from event payload"),
    ],
    "public.v_lote_kpi_monthly": [
        ("lote_name", "lot name"),
        ("name_kpi", "kpi name"),
        ("month_start", "month bucket"),
        ("avg_value", "average value"),
        ("sum_value", "sum value"),
        ("min_value", "minimum value"),
        ("max_value", "maximum value"),
        ("obs_count", "number of observations"),
        ("avg_quality_score", "average quality score"),
    ],
}

KPI_MAP = {
    "producao": "Producao",
    "produção": "Producao",
    "del": "DEL",
    "consumo": "Consumo",
    "feed cost": "Feed Cost",
    "custo de alimentacao": "Feed Cost",
    "custo com alimentacao": "Feed Cost",
    "gordura": "fat",
    "fat": "fat",
    "proteina": "pro",
    "proteína": "pro",
    "pro": "pro",
    "preco do leite": "preco_leite",
    "preço do leite": "preco_leite",
    "animais": "Animais",
    "marmitas": "Marmitas",
    "peso marmitas": "Peso Marmitas",
    "sobras": "Sobras",
    "feed efficiency": "Feed Efficiency",
    "total feed cost": "Total Feed Cost",
    "cow feed cost": "Cow Feed Cost",
    "receita do leite": "Receita do Leite",
    "mastite": "vaca_mastite",
}


def read_text(path):
    with open(path, "r", encoding="utf-8") as handle:
        return handle.read().strip()


def ollama_generate(model, prompt, temperature):
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": temperature,
            "num_predict": 400,
            "stop": ["\n\n\n", "Question:"]
        }
    }
    request = urllib.request.Request(
        "http://localhost:11434/api/generate",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    for attempt in range(3):
        try:
            with urllib.request.urlopen(request, timeout=120) as response:
                body = json.loads(response.read().decode("utf-8"))
            return body["response"].strip()
        except Exception as e:
            print(f"Ollama warning ({attempt+1}/3): {e}", file=sys.stderr)
            time.sleep(2)
    return ""


def extract_sql(text):
    match = re.search(r"```sql\s*(.*?)```", text, re.DOTALL | re.IGNORECASE)
    if match:
        return match.group(1).strip()
    match = re.search(r"```\s*(.*?)```", text, re.DOTALL)
    if match:
        return match.group(1).strip()
    return text.strip()


def normalize_sql_text(text):
    candidate = (text or "").strip()
    if not candidate:
        return ""

    lines = [line.rstrip() for line in candidate.splitlines()]
    candidate = "\n".join(line for line in lines if line.strip())
    lowered = candidate.lower().lstrip()

    if lowered.startswith(("select ", "with ")):
        return candidate

    select_match = re.search(r"(?is)\b(select|with)\b.*", candidate)
    if select_match:
        return select_match.group(0).strip()
    return ""


def generate_sql_with_retries(model, prompt, temperature, max_attempts=3):
    extra_instruction = ""
    for _ in range(max_attempts):
        full_prompt = prompt + extra_instruction
        raw = ollama_generate(model, full_prompt, temperature)
        sql_text = normalize_sql_text(extract_sql(raw))
        if sql_text:
            return sql_text
        extra_instruction = (
            "\n\nRETRY INSTRUCTION:\n"
            "Your previous answer was invalid. Return only executable PostgreSQL SQL starting with "
            "`SELECT` or `WITH`, with no explanation."
        )
    return ""


def detect_relevant_schema(task):
    tables = task.get("tables", [])
    relevant = []
    if "information_schema.columns" in tables:
        relevant.append(
            "information_schema.columns(table_schema, table_name, column_name, data_type, ordinal_position)"
        )
    if "farm" in tables:
        relevant.append(format_table("public.farm"))
    if "lote" in tables:
        relevant.append(format_table("public.lote"))
    if "kpi" in tables:
        relevant.append(format_table("public.kpi"))
    if "measure" in tables:
        relevant.append(format_table("public.measure"))
    if "dado_complementar" in tables:
        relevant.append(format_table("public.dado_complementar"))
    if "lote_profile" in tables:
        relevant.append(format_table("public.lote_profile"))
    if "measure_event_history" in tables:
        relevant.append(format_table("public.measure_event_history"))
    if "v_measure_enriched" in tables:
        relevant.append(format_table("public.v_measure_enriched"))
    if "v_lote_kpi_monthly" in tables:
        relevant.append(format_table("public.v_lote_kpi_monthly"))
    return "\n".join(relevant)


def format_table(table_name):
    lines = [f"- {table_name}"]
    for column, desc in SCHEMA_MAP[table_name]:
        lines.append(f"  - {column}: {desc}")
    return "\n".join(lines)


def detect_kpis(task):
    question = task["question"].lower()
    found = []
    for alias, real_name in KPI_MAP.items():
        if alias in question and real_name not in found:
            found.append(real_name)
    if not found and "measure" in task.get("tables", []):
        found = ["Producao", "DEL", "Consumo", "Feed Cost", "fat", "pro"]
    return found[:8]


def select_examples(task, context):
    question = task["question"].lower()
    examples = []
    if "dado_complementar" in task.get("tables", []):
        examples.append(context["example_dado"])
    if "lote" in question or "del" in question:
        examples.append(context["example_del"])
    if "produc" in question:
        examples.append(context["example_producao"])
    if "variação" in question or "compare" in question:
        examples.append(context["example_delta"])

    if "sem nenhuma medição" in question or "não possuem nenhuma medição" in question:
        examples.append(context["example_no_measure"])
    dedup = []
    for item in examples:
        if item not in dedup:
            dedup.append(item)
    return "\n\n".join(dedup[:2])


def build_prompt(task, context, shots="few"):
    relevant_schema = detect_relevant_schema(task)
    relevant_kpis = detect_kpis(task)
    kpi_text = ", ".join(relevant_kpis) if relevant_kpis else "None"
    examples = select_examples(task, context) if shots == "few" else ""
    examples_block = f"\nExamples:\n{examples}\n" if examples else ""
    return f"""You are generating PostgreSQL SQL for a local text-to-SQL benchmark.
Return only a SQL query. Do not use markdown fences. Do not explain your answer.

Question:
{task['question']}

Hard rules:
- Use PostgreSQL syntax only.
- Use only real tables and real columns shown below.
- Do not invent intermediate tables.
- Do not use pluralized names if they do not exist.
- If the task is KPI-based, join `public.measure`, `public.farm`, `public.lote`, and `public.kpi`.
- If the task is about complementary attributes like preco, gordura, proteina, ccs or cbt, use `public.dado_complementar`.
- If the task references monthly consolidated views, use `public.v_lote_kpi_monthly`.
- If the task references quality/backfill metadata, use `public.v_measure_enriched` or `public.measure_event_history`.
- Return only SQL.
- CRITICAL: Your final SQL MUST return EXACTLY the minimum columns asked. Do NOT include extra identifiers (like `id` or `name`) or metadata in your SELECT unless explicitly asked. The evaluator strictly compares column shapes.

Relevant schema:
{relevant_schema}

Likely KPI names for this task:
{kpi_text}

Common fake names that do NOT exist:
- lotes
- kpis
- indicadores
- registros
- producao
- consumo
- dados_complementares{examples_block}"""


def main():
    parser = argparse.ArgumentParser(description="Generate SQL predictions with Ollama.")
    parser.add_argument("--config", required=True, help="Path to config JSON.")
    parser.add_argument("--tasks", required=True, help="Path to tasks JSONL.")
    parser.add_argument("--output-dir", required=True, help="Directory to write <task_id>.sql.")
    parser.add_argument("--model", default="ministral-3:14b", help="Ollama model name.")
    parser.add_argument("--shots", default="few", choices=["zero", "few"], help="Prompt mode: zero-shot or few-shot.")
    args = parser.parse_args()

    config = load_json(args.config)
    tasks = load_jsonl(args.tasks)
    temperature = config.get("model", {}).get("temperature", 0.0)
    os.makedirs(args.output_dir, exist_ok=True)
    context = {
        "example_delta": """Question: Qual foi a variação de produção entre fevereiro e janeiro de 2026?\nSQL:\nSELECT ROUND((feb - jan)::numeric, 4) AS delta_value FROM (\n  SELECT\n  SUM(CASE WHEN m.date_record >= DATE '2026-01-01' AND m.date_record < DATE '2026-02-01' THEN m.value END) AS jan,\n  SUM(CASE WHEN m.date_record >= DATE '2026-02-01' AND m.date_record < DATE '2026-03-01' THEN m.value END) AS feb\n  FROM public.measure m\n  JOIN public.kpi k ON k.id = m.id_kpi_mea\n  WHERE k.name_kpi = 'Producao'\n) sub;""",
        "example_producao": """Question: Mostre a produção total da fazenda Parousia em janeiro de 2026.\nSQL:\nSELECT ROUND(SUM(m.value)::numeric, 4) AS total_producao\nFROM public.measure m\nJOIN public.farm f ON f.id = m.farm_id\nJOIN public.kpi k ON k.id = m.id_kpi_mea\nWHERE f.name = 'Parousia'\n  AND k.name_kpi = 'Producao'\n  AND m.date_record >= DATE '2026-01-01'\n  AND m.date_record < DATE '2026-02-01';""",
        "example_del": """Question: Qual é o DEL mais recente do Lote D da fazenda Parousia?\nSQL:\nSELECT l.name AS lote_name, m.date_record, m.value\nFROM public.measure m\nJOIN public.farm f ON f.id = m.farm_id\nJOIN public.lote l ON l.id = m.lote_id\nJOIN public.kpi k ON k.id = m.id_kpi_mea\nWHERE f.name = 'Parousia'\n  AND l.name = 'Lote D'\n  AND k.name_kpi = 'DEL'\nORDER BY m.date_record DESC\nLIMIT 1;""",
        "example_dado": """Question: Mostre os valores de gordura e proteína mais recentes da tabela complementar.\nSQL:\nWITH latest AS (\n  SELECT atributo, MAX(data_ref) AS max_date\n  FROM public.dado_complementar GROUP BY atributo\n)\nSELECT d.atributo, d.value\nFROM public.dado_complementar d\nJOIN latest l ON d.atributo = l.atributo AND d.data_ref = l.max_date\nWHERE d.atributo IN ('gordura', 'proteina')\nORDER BY d.atributo;""",
        "example_no_measure": """Question: Quais lotes não possuem nenhuma medição registrada?\nSQL:\nSELECT l.id, l.name\nFROM public.lote l\nLEFT JOIN public.measure m ON m.lote_id = l.id\nWHERE m.id IS NULL\nORDER BY l.id;""",
    }

    for task in tasks:
        if task.get("mode", "lite") != "lite":
            continue
        target = os.path.join(args.output_dir, f"{task['task_id']}.sql")
        if os.path.exists(target):
            continue
        started_at = datetime.now(timezone.utc)
        started_perf = time.perf_counter()
        prompt = build_prompt(task, context, shots=args.shots)
        sql_text = generate_sql_with_retries(args.model, prompt, temperature)
        used_fallback_sql = False
        if not sql_text:
            sql_text = "SELECT 1 WHERE FALSE;"
            used_fallback_sql = True
        duration_seconds = round(time.perf_counter() - started_perf, 6)
        completed_at = datetime.now(timezone.utc)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(sql_text + "\n")
        metadata = {
            "task_id": task["task_id"],
            "started_at": started_at.isoformat(),
            "completed_at": completed_at.isoformat(),
            "generation_time_seconds": duration_seconds,
            "model": args.model,
            "shots": args.shots,
            "used_fallback_sql": used_fallback_sql,
        }
        metadata_path = os.path.join(args.output_dir, f"{task['task_id']}.meta.json")
        with open(metadata_path, "w", encoding="utf-8") as handle:
            json.dump(metadata, handle, ensure_ascii=True, indent=2)
        print(f"Wrote {target}")


if __name__ == "__main__":
    main()
