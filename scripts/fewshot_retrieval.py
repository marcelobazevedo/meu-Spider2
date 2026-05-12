from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any, Dict, List, Set


def split_few_shot_examples(markdown_text: str) -> List[str]:
    text = str(markdown_text or "")
    if not text.strip():
        return []
    parts = re.split(r"(?m)^##\s+Example\s+\d+\s*$", text)
    if len(parts) <= 1:
        return [text.strip()]
    return [part.strip() for part in parts[1:] if part.strip()]


def _tokenize(text: str) -> Set[str]:
    return {t.lower() for t in re.findall(r"[a-zA-Z0-9_]+", str(text or "")) if len(t) >= 3}


def _extract_sql_from_block(block: str) -> str:
    m = re.search(r"```sql\s*\n(.*?)\n```", block, flags=re.IGNORECASE | re.DOTALL)
    if m:
        return m.group(1).strip()
    m2 = re.search(r"(WITH\s+.*?;|SELECT\s+.*?;)", block, flags=re.IGNORECASE | re.DOTALL)
    return (m2.group(1).strip() if m2 else "")


def _sql_signature(sql: str) -> Set[str]:
    s = str(sql or "").lower()
    sig: Set[str] = set()
    checks = [
        ("group by", "group_by"),
        ("distinct on", "distinct_on"),
        ("row_number()", "row_number"),
        ("date_trunc('month'", "month_bucket"),
        ("order by", "order_by"),
        (" limit ", "limit"),
        (" join ", "join"),
        (" avg(", "agg_avg"),
        (" sum(", "agg_sum"),
        (" min(", "agg_min"),
        (" max(", "agg_max"),
        (" count(", "agg_count"),
        (" percentile_cont(", "agg_percentile"),
    ]
    padded = f" {s} "
    for pattern, name in checks:
        if pattern in padded:
            sig.add(name)
    return sig


def _infer_question_signature(question: str) -> Set[str]:
    q = str(question or "").lower()
    sig: Set[str] = set()
    if any(k in q for k in ("por ", "cada ", "quais ", "lotes", "indicadores")):
        sig.add("group_by")
    if any(k in q for k in ("mais recente", "mais recentes", "últimos", "ultimos", "dia mais recente")):
        sig.add("order_by")
    if any(k in q for k in ("top", "maiores", "menores", "registros mais recentes")):
        sig.add("limit")
        sig.add("order_by")
    if "mês" in q or "mes " in q or "mensal" in q:
        sig.add("month_bucket")
    if any(k in q for k in ("média", "media")):
        sig.add("agg_avg")
    if "soma" in q or "total" in q:
        sig.add("agg_sum")
    if "menor" in q or "mínimo" in q or "minimo" in q:
        sig.add("agg_min")
    if "maior" in q or "máximo" in q or "maximo" in q:
        sig.add("agg_max")
    if "quantos" in q or "contagem" in q:
        sig.add("agg_count")
    if "mediana" in q or "percentil" in q:
        sig.add("agg_percentile")
    return sig


def _jaccard(a: Set[str], b: Set[str]) -> float:
    if not a or not b:
        return 0.0
    inter = len(a & b)
    union = len(a | b)
    return (inter / union) if union else 0.0


def _build_example_index(markdown_text: str) -> List[Dict[str, Any]]:
    examples = split_few_shot_examples(markdown_text)
    indexed: List[Dict[str, Any]] = []
    for i, ex in enumerate(examples, start=1):
        sql = _extract_sql_from_block(ex)
        indexed.append(
            {
                "id": f"ex_{i:03d}",
                "text": ex,
                "tokens": sorted(_tokenize(ex)),
                "sql_signature": sorted(_sql_signature(sql)),
            }
        )
    return indexed


def _load_or_build_index(markdown_text: str, index_path: Path | None) -> List[Dict[str, Any]]:
    if index_path and index_path.exists():
        try:
            items = []
            for line in index_path.read_text(encoding="utf-8").splitlines():
                line = line.strip()
                if not line:
                    continue
                items.append(json.loads(line))
            if items:
                return items
        except Exception:
            pass

    items = _build_example_index(markdown_text)
    if index_path:
        try:
            payload = "\n".join(json.dumps(it, ensure_ascii=False) for it in items)
            index_path.write_text(payload + ("\n" if payload else ""), encoding="utf-8")
        except Exception:
            pass
    return items


def select_few_shot_examples(
    markdown_text: str,
    question: str,
    tables: List[str] | None = None,
    *,
    top_k: int = 2,
    max_chars: int = 2200,
    diversity_lambda: float = 0.7,
    index_path: Path | None = None,
) -> str:
    if not str(markdown_text or "").strip():
        return ""
    index_items = _load_or_build_index(markdown_text, index_path)
    if not index_items:
        return ""

    q_tokens = _tokenize(question)
    table_tokens = {str(t).split(".")[-1].lower() for t in (tables or []) if str(t).strip()}
    q_sig = _infer_question_signature(question)
    q_all_tokens = q_tokens | table_tokens

    scored: List[Dict[str, Any]] = []
    for it in index_items:
        ex_tokens = set(it.get("tokens", []))
        ex_sig = set(it.get("sql_signature", []))
        sem = _jaccard(q_all_tokens, ex_tokens)
        sig = _jaccard(q_sig, ex_sig) if q_sig else 0.0
        table_bonus = 0.0
        if table_tokens:
            table_bonus = 0.15 * min(1.0, len(table_tokens & ex_tokens) / max(1, len(table_tokens)))
        rel = (0.65 * sem) + (0.35 * sig) + table_bonus
        scored.append({"item": it, "rel": rel})

    scored.sort(key=lambda x: x["rel"], reverse=True)
    pool = scored[: min(len(scored), max(6, top_k * 4))]
    if not pool:
        return ""

    # MMR (similaridade + diversidade)
    selected: List[Dict[str, Any]] = []
    selected_ids: Set[str] = set()
    top_k = max(1, top_k)
    diversity_lambda = max(0.0, min(1.0, diversity_lambda))

    while len(selected) < top_k and pool:
        best_idx = -1
        best_score = -1e9
        for i, cand in enumerate(pool):
            cid = cand["item"]["id"]
            if cid in selected_ids:
                continue
            rel = cand["rel"]
            if not selected:
                mmr = rel
            else:
                c_sig = set(cand["item"].get("sql_signature", []))
                c_tok = set(cand["item"].get("tokens", []))
                max_sim = 0.0
                for sel in selected:
                    s_sig = set(sel["item"].get("sql_signature", []))
                    s_tok = set(sel["item"].get("tokens", []))
                    sim = 0.5 * _jaccard(c_sig, s_sig) + 0.5 * _jaccard(c_tok, s_tok)
                    if sim > max_sim:
                        max_sim = sim
                mmr = diversity_lambda * rel - (1.0 - diversity_lambda) * max_sim
            if mmr > best_score:
                best_score = mmr
                best_idx = i
        if best_idx < 0:
            break
        chosen = pool[best_idx]
        selected.append(chosen)
        selected_ids.add(chosen["item"]["id"])
        pool.pop(best_idx)

    text = "\n\n".join(sel["item"]["text"] for sel in selected).strip()
    if len(text) > max_chars:
        text = text[:max_chars]
    return text

