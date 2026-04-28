import os
import re
import json
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Tuple


ROOT = Path(__file__).resolve().parents[1]
CONTEXT_DIR = ROOT / "context"
TEMPLATE_FILENAME = "error_analysis_template.md"
DEFAULT_CONTEXT_ALLOWLIST = [
    "schema_reference.md",
    "prompt_contract.md",
    "few_shot_examples.md",
    TEMPLATE_FILENAME,
]


def _sanitize_model_name(model_name: str) -> str:
    text = str(model_name or "unknown-model").strip().lower()
    text = re.sub(r"[^a-z0-9]+", "_", text)
    text = re.sub(r"_+", "_", text).strip("_")
    return text or "unknown_model"


def get_model_error_analysis_filename(config: Dict[str, Any]) -> str:
    model_name = str(config.get("model", {}).get("name", "unknown-model"))
    return f"error_analysis_{_sanitize_model_name(model_name)}.md"


def _default_template_content() -> str:
    return (
        "# Error Analysis Template\n\n"
        "Use this file as the generic baseline for all models.\n\n"
        "## Generic failure taxonomy\n\n"
        "- schema_grounding_error: invented/mismatched tables or columns\n"
        "- output_contract_error: wrong shape/order/alias in final result\n"
        "- aggregation_logic_error: wrong aggregation level (detail vs final scalar)\n"
        "- recency_logic_error: latest-by-group vs latest-global mismatch\n"
        "- ordering_determinism_error: missing or unstable ORDER BY\n"
        "- date_bucket_error: timestamp/date mismatch in monthly buckets\n"
        "- execution_error: SQL fails in PostgreSQL\n\n"
        "## Generic intervention checklist\n\n"
        "1. Reinforce schema grounding (real table/column names only)\n"
        "2. Enforce output contract (columns, order, aliases, cardinality)\n"
        "3. Add execution-guided repair loops\n"
        "4. Add deterministic ordering for list outputs\n"
        "5. Add few-shot patterns for top-N, latest-by-group, scalar differences\n"
        "6. Track per-task failures to drive targeted prompt updates\n"
    )


def ensure_template_file() -> Path:
    CONTEXT_DIR.mkdir(parents=True, exist_ok=True)
    template_path = CONTEXT_DIR / TEMPLATE_FILENAME
    if not template_path.exists():
        template_path.write_text(_default_template_content(), encoding="utf-8")
    return template_path


def ensure_model_error_analysis_file(config: Dict[str, Any]) -> Path:
    template_path = ensure_template_file()
    filename = get_model_error_analysis_filename(config)
    target_path = CONTEXT_DIR / filename
    if target_path.exists():
        return target_path

    model_name = str(config.get("model", {}).get("name", "unknown-model"))
    header = (
        f"# Error Analysis: `{model_name}`\n\n"
        f"Generated automatically on {datetime.now(timezone.utc).isoformat()}.\n\n"
    )
    body = template_path.read_text(encoding="utf-8")
    target_path.write_text(header + body + "\n", encoding="utf-8")
    return target_path


def normalize_context_allowlist(config: Dict[str, Any]) -> Tuple[list[str], str]:
    agent_cfg = config.setdefault("agent", {})
    allowlist = list(agent_cfg.get("context_files_allowlist") or DEFAULT_CONTEXT_ALLOWLIST)
    model_file = get_model_error_analysis_filename(config)

    cleaned = []
    for name in allowlist:
        name_s = str(name).strip()
        if not name_s:
            continue
        if re.fullmatch(r"error_analysis_.*\.md", name_s):
            continue
        cleaned.append(name_s)

    if TEMPLATE_FILENAME not in cleaned:
        cleaned.append(TEMPLATE_FILENAME)
    cleaned.append(model_file)

    dedup = []
    seen = set()
    for item in cleaned:
        if item in seen:
            continue
        seen.add(item)
        dedup.append(item)

    agent_cfg["context_files_allowlist"] = dedup
    return dedup, model_file


def append_model_eval_snapshot(config: Dict[str, Any], mode: str, summary: Dict[str, Any]) -> Path:
    target_path = ensure_model_error_analysis_file(config)
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%SZ")
    lines = [
        f"\n## Auto Snapshot ({stamp})",
        f"- mode: `{mode}`",
        f"- total_tasks: `{summary.get('total_tasks', 0)}`",
        f"- success_rate_pct: `{summary.get('success_rate_pct', 0.0)}`",
        f"- exact_match_accuracy_pct: `{summary.get('exact_match_accuracy_pct', 0.0)}`",
        f"- execution_accuracy_pct: `{summary.get('execution_accuracy_pct', 0.0)}`",
        f"- execution_accuracy_value_only_pct: `{summary.get('execution_accuracy_value_only_pct', 0.0)}`",
        f"- avg_levenshtein_pct: `{summary.get('avg_levenshtein_pct', 0.0)}`",
        f"- valid_efficiency_score_pct: `{summary.get('valid_efficiency_score_pct', 0.0)}`",
    ]
    if "agent_fatal_error_rate" in summary:
        lines.append(f"- agent_fatal_error_rate: `{summary.get('agent_fatal_error_rate')}`")
    if "agent_validated_rate" in summary:
        lines.append(f"- agent_validated_rate: `{summary.get('agent_validated_rate')}`")
    with open(target_path, "a", encoding="utf-8") as handle:
        handle.write("\n".join(lines) + "\n")
    return target_path


def _classify_error_text(error_text: str) -> str:
    text = str(error_text or "").lower()
    if not text:
        return "unknown_error"
    if "nenhum candidato válido foi gerado" in text or "empty/invalid sql" in text:
        return "generation_failure"
    if "contrato de resultado" in text:
        return "output_contract_error"
    if "aggregate function calls cannot be nested" in text:
        return "aggregation_logic_error"
    if "does not exist" in text and ("relation" in text or "column" in text):
        return "schema_grounding_error"
    if "syntax error" in text:
        return "sql_syntax_error"
    if "timeout" in text:
        return "timeout_error"
    return "execution_error"


def append_runtime_task_event(
    config: Dict[str, Any],
    mode: str,
    task_id: str,
    success: bool,
    error_message: str | None = None,
    meta: Dict[str, Any] | None = None,
) -> Path:
    """
    Registra evento em tempo de execução (task-level) para few-shot/agent.
    """
    target_path = ensure_model_error_analysis_file(config)
    if success:
        return target_path
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%SZ")
    category = _classify_error_text(error_message or "")
    meta = meta or {}
    retry_count = meta.get("retry_count")
    validated = meta.get("validated")
    line = (
        f"- [{stamp}] mode=`{mode}` task=`{task_id}` success=`{bool(success)}` "
        f"category=`{category}` validated=`{validated}` retry_count=`{retry_count}` "
        f"error=`{str(error_message or '').strip()[:240]}`"
    )
    with open(target_path, "a", encoding="utf-8") as handle:
        handle.write("\n## Runtime Event\n")
        handle.write(line + "\n")
    return target_path


def _load_status_by_task(pred_root: Path) -> Dict[str, Dict[str, Any]]:
    statuses: Dict[str, Dict[str, Any]] = {}
    if not pred_root.exists():
        return statuses
    for sf in sorted(pred_root.glob("*/status.json")):
        try:
            data = json.loads(sf.read_text(encoding="utf-8"))
            tid = str(data.get("task_id") or sf.parent.name)
            statuses[tid] = data
        except Exception:
            continue
    return statuses


def append_model_eval_taxonomy(
    config: Dict[str, Any],
    mode: str,
    summary: Dict[str, Any],
    details: List[Dict[str, Any]],
    predictions_root: str,
) -> Path:
    """
    Consolida taxonomia automática por rodada com exemplos e sugestões.
    """
    target_path = ensure_model_error_analysis_file(config)
    pred_root = Path(predictions_root) / mode
    statuses = _load_status_by_task(pred_root)

    categories = Counter()
    examples: Dict[str, list[str]] = defaultdict(list)

    for item in details:
        task_id = str(item.get("task_id", "unknown"))
        status = statuses.get(task_id, {})
        status_success = bool(status.get("success", False))
        ex_val = item.get("ex")
        exec_error = str(item.get("exec_error") or "").strip()
        status_error = str(status.get("error_message") or status.get("fatal_error") or "").strip()

        if item.get("status") == "missing_prediction":
            cat = "missing_prediction"
            msg = "missing prediction artifact"
        elif not status_success:
            cat = _classify_error_text(status_error)
            msg = status_error or "status.success=false"
        elif ex_val == 1:
            # Arquivo de erro: não registrar acertos.
            continue
        elif exec_error:
            cat = _classify_error_text(exec_error)
            msg = exec_error
        else:
            cat = "wrong_result"
            msg = "ex=0 without execution error"

        categories[cat] += 1
        if len(examples[cat]) < 3:
            examples[cat].append(f"{task_id}: {msg[:220]}")

    suggestions_map = {
        "output_contract_error": "Reforcar prompt/few-shot de shape/ordem/alias; validar contrato antes de aceitar SQL.",
        "aggregation_logic_error": "Adicionar exemplos com CTE/subquery para evitar agregacao aninhada no mesmo nivel.",
        "schema_grounding_error": "Aumentar grounding de schema e mapeamentos KPI; reforcar colunas permitidas.",
        "generation_failure": "Reduzir rigidez excessiva de guardrails e melhorar prompt de repair para gerar candidato valido.",
        "sql_syntax_error": "Adicionar lint/rewrite defensivo para sintaxe PostgreSQL antes da execucao.",
        "timeout_error": "Ajustar timeout/modelo ou reduzir contexto por etapa.",
        "missing_prediction": "Garantir isolamento por output-dir para evitar mistura de artefatos.",
        "wrong_result": "Reforcar exemplos de logica de negocio e ordenacao deterministica.",
    }

    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%SZ")
    total_errors = sum(categories.values())
    lines = [
        f"\n## Auto Taxonomy ({stamp})",
        f"- mode: `{mode}`",
        f"- total_tasks: `{summary.get('total_tasks', 0)}`",
        f"- total_error_tasks: `{total_errors}`",
        f"- execution_accuracy_pct: `{summary.get('execution_accuracy_pct', 0.0)}`",
        "",
        "### Category Counts",
    ]

    for cat, cnt in categories.most_common():
        lines.append(f"- `{cat}`: `{cnt}`")

    lines.append("")
    lines.append("### Task Examples")
    for cat, items in categories.most_common():
        lines.append(f"- `{cat}`:")
        for ex in examples.get(cat, []):
            lines.append(f"  - {ex}")

    lines.append("")
    lines.append("### Suggested Interventions")
    for cat, cnt in categories.most_common():
        if cat == "success":
            continue
        suggestion = suggestions_map.get(cat, "Investigar categoria e adicionar regra/few-shot especifico.")
        lines.append(f"- `{cat}` ({cnt}): {suggestion}")

    with open(target_path, "a", encoding="utf-8") as handle:
        handle.write("\n".join(lines) + "\n")
    return target_path
