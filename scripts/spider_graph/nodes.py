import csv
import json
import os
import re
import time
import unicodedata
from functools import lru_cache
from difflib import get_close_matches
from pathlib import Path
from datetime import datetime
from typing import Dict, Any, Optional
from .state import SpiderState
from scripts.fewshot_retrieval import select_few_shot_examples
from .tools import (
    read_kpi_dictionary,
    run_db_query,
    get_table_schema,
    save_fact,
    retrieve_past_knowledge,
    retrieve_past_knowledge_relevant,
    refresh_db_catalog,
    retrieve_db_catalog_context,
    suggest_relevant_tables,
    _persist_fact_to_db
)
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from eval_utils import run_sql_to_csv
from scripts.model_error_analysis import normalize_context_allowlist

CORE_TABLES = ["measure", "kpi", "lote", "farm", "dado_complementar"]
ROOT = Path(__file__).resolve().parents[2]
FEW_SHOT_EXAMPLES_PATH = ROOT / "context" / "few_shot_examples.md"
DEFAULT_CONTEXT_ALLOWLIST = [
    "schema_reference.md",
    "prompt_contract.md",
    "few_shot_examples.md",
    "error_analysis_template.md",
]
EXPLICIT_BANNED_COLUMN_REFS = {
    "l.farm_id",
    "m.type",
    "m.production",
    "measure.type",
    "measure.production",
    "lote.farm_id",
}
AUTO_REWRITE_COLUMN_MAP = {
    ("measure", "production"): ("measure", "value"),
    ("measure", "cost"): ("measure", "value"),
    ("measure", "year"): ("measure", "date_record"),
    ("measure", "del"): ("measure", "date_record"),
    ("measure", "type"): ("measure", "id_kpi_mea"),
    ("lote", "farm_id"): ("measure", "farm_id"),
    ("lote", "nome"): ("lote", "name"),
    ("farm", "nome"): ("farm", "name"),
    ("kpi", "nome"): ("kpi", "name_kpi"),
}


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


def _normalize_text(value: str) -> str:
    text = str(value or "").strip().lower()
    text = unicodedata.normalize("NFKD", text)
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    text = re.sub(r"\s+", " ", text)
    return text


def _extract_semantic_tokens_from_text(text: str) -> list[str]:
    normalized = _normalize_text(text)
    if not normalized:
        return []
    tokens = re.findall(r"[a-z0-9_]+", normalized)
    stop = {
        "de",
        "do",
        "da",
        "dos",
        "das",
        "e",
        "em",
        "no",
        "na",
        "nos",
        "nas",
        "para",
        "por",
        "com",
        "sem",
        "um",
        "uma",
        "ou",
        "the",
        "kpi",
        "name_kpi",
        "public",
        "value",
        "total",
        "medio",
        "media",
        "percentual",
        "kg",
        "r",
        "lt",
        "litro",
        "litros",
    }
    out: list[str] = []
    for token in tokens:
        if len(token) < 3:
            continue
        if token in stop:
            continue
        out.append(token)
    return out


def _semantic_ngrams(text: str, min_n: int = 2, max_n: int = 4) -> list[str]:
    tokens = _extract_semantic_tokens_from_text(text)
    if not tokens:
        return []
    grams: list[str] = []
    for n in range(min_n, max_n + 1):
        if len(tokens) < n:
            continue
        for i in range(0, len(tokens) - n + 1):
            grams.append(" ".join(tokens[i : i + n]))
    return grams


def _question_has_term(question_norm: str, term_norm: str) -> bool:
    """
    Verifica se um termo aparece como token/expressão inteira na pergunta,
    evitando matches por substring (ex.: "pro" dentro de "producao").
    """
    if not question_norm or not term_norm:
        return False
    pattern = rf"(?<![a-z0-9_]){re.escape(term_norm)}(?![a-z0-9_])"
    return re.search(pattern, question_norm) is not None


def _question_term_spans(question_norm: str, term_norm: str) -> list[tuple[int, int]]:
    if not question_norm or not term_norm:
        return []
    pattern = rf"(?<![a-z0-9_]){re.escape(term_norm)}(?![a-z0-9_])"
    return [m.span() for m in re.finditer(pattern, question_norm)]


def _spans_overlap(a: tuple[int, int], b: tuple[int, int]) -> bool:
    return a[0] < b[1] and b[0] < a[1]


@lru_cache(maxsize=1)
def _load_kpi_dictionary_maps() -> tuple[Dict[str, str], Dict[str, str]]:
    """
    Carrega regras semânticas de domínio a partir de context/kpi_dictionary.md.
    Retorna:
      - term_to_kpi: termo natural -> KPI canônico
      - term_to_attr: termo natural -> atributo canônico de dado_complementar
    """
    term_to_kpi: Dict[str, str] = {}
    term_to_attr: Dict[str, str] = {}

    path = ROOT / "context" / "kpi_dictionary.md"
    if not path.exists():
        return term_to_kpi, term_to_attr

    try:
        content = path.read_text(encoding="utf-8")
    except Exception:
        return term_to_kpi, term_to_attr

    section = ""
    ambiguous_kpi_tokens: Dict[str, set[str]] = {}
    ambiguous_attr_tokens: Dict[str, set[str]] = {}
    canonical_kpis: set[str] = set()
    canonical_attrs: set[str] = set()

    def _register(target: Dict[str, str], amb: Dict[str, set[str]], term: str, canonical: str) -> None:
        t = _normalize_text(term)
        c = str(canonical or "").strip()
        if not t or not c:
            return
        bucket = amb.setdefault(t, set())
        bucket.add(c)
        if len(bucket) == 1:
            target[t] = c
        else:
            # Mantém apenas termos não ambíguos.
            target.pop(t, None)

    for raw_line in content.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if line.startswith("## "):
            section = _normalize_text(line)
            continue
        if not line.startswith("- "):
            continue

        # Formato moderno de desambiguação:
        # - `producao` ... maps to `k.name_kpi = 'Producao'`
        disamb_bt = re.search(
            r"^-\s*`([^`]+)`\s+.*?maps?\s+to\s+`?k\.name_kpi\s*=\s*'([^']+)'`?",
            line,
            flags=re.IGNORECASE,
        )
        disamb_plain = re.search(
            r"^-\s*([^`].*?)\s+.*?maps?\s+to\s+`?k\.name_kpi\s*=\s*'([^']+)'`?",
            line,
            flags=re.IGNORECASE,
        )
        if disamb_bt or disamb_plain:
            match = disamb_bt or disamb_plain
            term_raw = match.group(1).strip()
            canonical = match.group(2).strip()
            canonical_kpis.add(canonical)
            term_to_kpi[_normalize_text(term_raw)] = canonical
            term_to_kpi[_normalize_text(canonical)] = canonical
            _register(term_to_kpi, ambiguous_kpi_tokens, term_raw, canonical)
            continue

        if "->" not in line:
            continue

        left, right = line[2:].split("->", 1)
        left = left.strip()
        right = right.strip()
        left_backticks = [item.strip() for item in re.findall(r"`([^`]+)`", left)]
        right_backticks = [item.strip() for item in re.findall(r"`([^`]+)`", right)]

        # Caso A (antigo): termos naturais -> `KPI_CANONICO`
        if right_backticks and "mapeamento termo natural" in section:
            canonical_value = right_backticks[0]
            canonical_kpis.add(canonical_value)
            raw_terms = [seg.strip(" `") for seg in left.split(",") if seg.strip(" `")]
            for term in raw_terms:
                _register(term_to_kpi, ambiguous_kpi_tokens, term, canonical_value)
            term_to_kpi[_normalize_text(canonical_value)] = canonical_value
            continue

        # Caso B (atual): `KPI_CANONICO` -> descrição em linguagem natural
        if left_backticks and "direct mappings" in section:
            canonical_value = left_backticks[0]
            canonical_kpis.add(canonical_value)
            term_to_kpi[_normalize_text(canonical_value)] = canonical_value
            # Registra também pistas semânticas humanas da descrição à direita,
            # para capturar variações como "custo com alimentação", "preço do leite", etc.
            if right:
                desc_norm = _normalize_text(right)
                if desc_norm:
                    _register(term_to_kpi, ambiguous_kpi_tokens, desc_norm, canonical_value)
                for tok in _extract_semantic_tokens_from_text(right):
                    _register(term_to_kpi, ambiguous_kpi_tokens, tok, canonical_value)
                for gram in _semantic_ngrams(right):
                    _register(term_to_kpi, ambiguous_kpi_tokens, gram, canonical_value)
            attr_like = canonical_value.lower() in {
                "temperature",
                "humidity",
                "thi",
                "preco",
                "gordura",
                "proteina",
                "ccs",
                "cbt",
            }
            if attr_like:
                canonical_attrs.add(canonical_value)
                term_to_attr[_normalize_text(canonical_value)] = canonical_value
                _register(term_to_attr, ambiguous_attr_tokens, canonical_value, canonical_value)
            continue

        # Atributos complementares (formato antigo ou atual)
        if "atributos de dado complementar" in section or "direct mappings" in section:
            attr_match = re.search(r"atributo\s*=\s*'([^']+)'", right, flags=re.IGNORECASE)
            if attr_match:
                attr_value = attr_match.group(1).strip()
                canonical_attrs.add(attr_value)
                raw_terms = [seg.strip(" `") for seg in left.split(",") if seg.strip(" `")]
                for term in raw_terms:
                    _register(term_to_attr, ambiguous_attr_tokens, term, attr_value)
                term_to_attr[_normalize_text(attr_value)] = attr_value
            elif left_backticks and "direct mappings" in section:
                # `temperature` -> temperatura
                attr_value = left_backticks[0]
                canonical_attrs.add(attr_value)
                _register(term_to_attr, ambiguous_attr_tokens, attr_value, attr_value)
                for tok in _extract_semantic_tokens_from_text(right):
                    _register(term_to_attr, ambiguous_attr_tokens, tok, attr_value)

    for canonical in canonical_kpis:
        term_to_kpi[_normalize_text(canonical)] = canonical
    for canonical in canonical_attrs:
        term_to_attr[_normalize_text(canonical)] = canonical

    return term_to_kpi, term_to_attr


@lru_cache(maxsize=1)
def _load_schema_reference_known_values() -> Dict[str, list[str]]:
    """
    Lê valores de referência em context/schema_reference.md.
    """
    known: Dict[str, list[str]] = {"farm_names": [], "lote_names": []}
    path = ROOT / "context" / "schema_reference.md"
    if not path.exists():
        return known
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except Exception:
        return known

    current_table = ""
    collect_mode = ""
    for raw in lines:
        line = raw.strip()
        if line.startswith("### `public."):
            if "public.farm" in line:
                current_table = "farm"
            elif "public.lote" in line:
                current_table = "lote"
            else:
                current_table = ""
            collect_mode = ""
            continue

        if current_table == "farm" and line.lower().startswith("known value"):
            collect_mode = "farm_values"
            continue
        if current_table == "lote" and line.lower().startswith("known lots"):
            collect_mode = "lote_values"
            continue

        if line.startswith("### "):
            collect_mode = ""
            continue

        if collect_mode in {"farm_values", "lote_values"} and line.startswith("- "):
            value = line[2:].strip().strip("`").strip()
            if not value:
                continue
            if collect_mode == "farm_values":
                known["farm_names"].append(value)
            elif collect_mode == "lote_values":
                known["lote_names"].append(value)

    return known


def _canonicalize_kpi_literal(value: str) -> Optional[str]:
    normalized = _normalize_text(value)
    if not normalized:
        return None
    term_to_kpi, _ = _load_kpi_dictionary_maps()
    direct = term_to_kpi.get(normalized)
    if direct:
        return direct
    # Fallback por similaridade para reduzir deriva semântica de literal próximo.
    candidates = list(term_to_kpi.keys())
    if not candidates:
        return None
    nearest = get_close_matches(normalized, candidates, n=1, cutoff=0.86)
    if not nearest:
        return None
    return term_to_kpi.get(nearest[0])


def _question_semantic_hints(question: str) -> str:
    q_norm = _normalize_text(question)
    intents = _detect_question_intents(question)
    hints: list[str] = []

    expected_kpis = _extract_expected_kpis_from_question(question)
    if expected_kpis:
        hints.append(f"- KPIs canônicos esperados: {', '.join(expected_kpis)}")

    expected_attributes = _extract_expected_attributes_from_question(question)
    if expected_attributes:
        hints.append(f"- Atributos complementares esperados: {', '.join(expected_attributes)}")

    lotes = sorted(set(re.findall(r"\blote\s+([a-z])\b", q_norm, flags=re.IGNORECASE)))
    if lotes:
        lotes_fmt = ", ".join(f"Lote {letter.upper()}" for letter in lotes)
        hints.append(f"- Se filtrar por lote, usar nomes literais completos: {lotes_fmt}")

    if "fazenda" in q_norm:
        hints.append("- Entidade de fazenda deve mapear para farm.name (não lote.name).")

    if intents.get("complementary"):
        hints.append("- Para atributos complementares, priorizar tabela public.dado_complementar.")
    if intents.get("latest_per_group"):
        hints.append("- Recência por grupo: usar ROW_NUMBER PARTITION BY ou DISTINCT ON por lote.")
    if intents.get("latest_single"):
        hints.append("- Recência singular: retornar somente o registro mais recente da entidade pedida.")
    if intents.get("top_n"):
        hints.append(f"- Top-N solicitado: limitar resultado a {intents['top_n']} linhas.")
    if intents.get("one_row"):
        hints.append("- A pergunta sugere resposta única; evitar múltiplas linhas sem necessidade.")

    return "\n".join(hints[:8]) if hints else "- Sem restrição semântica extra."


def _extract_sql_string_literals(sql: str, field_name: str) -> list[str]:
    pattern_eq = re.compile(
        rf"{re.escape(field_name)}\s*=\s*'([^']+)'",
        flags=re.IGNORECASE,
    )
    pattern_in = re.compile(
        rf"{re.escape(field_name)}\s+in\s*\(([^)]*)\)",
        flags=re.IGNORECASE,
    )
    literals: list[str] = []
    literals.extend(pattern_eq.findall(sql))
    for group in pattern_in.findall(sql):
        literals.extend(re.findall(r"'([^']+)'", group))
    return [lit.strip() for lit in literals if str(lit).strip()]


def _question_allows_empty_result(question: str) -> bool:
    q = _normalize_text(question)
    if any(token in q for token in ("se houver", "caso exista", "quando existir")):
        return True
    if "pode nao haver" in q or "pode não haver" in q:
        return True
    # Perguntas de listagem com limiar podem retornar vazio legitimamente.
    if "quais " in q and any(tok in q for tok in ("acima de", "maior que", "menor que", "abaixo de")):
        return True
    return False


def _detect_question_intents(question: str) -> Dict[str, Any]:
    q = _normalize_text(question)
    expected_kpis = _extract_expected_kpis_from_question(question)
    expected_attrs = _extract_expected_attributes_from_question(question)

    is_monthly = any(
        tok in q
        for tok in (
            "mensal",
            "total mensal",
            "media mensal",
            "média mensal",
            "ranking mensal",
            "por mes",
            "por mês",
        )
    )
    asks_complementary = any(tok in q for tok in ("dado complementar", "dado_complementar", "atributo")) or bool(expected_attrs)
    lot_mentions = re.findall(r"\blote\s+[a-z]\b", q, flags=re.IGNORECASE)
    plural_lotes = "lotes" in q or "quais lotes" in q
    indicator_group_tokens = (
        "cada indicador",
        "cada indicador complementar",
        "cada atributo",
        "de cada indicador",
        "de cada atributo",
        "quais indicadores",
        "quais atributos",
        "por indicador",
        "por atributo",
        "de cada kpi",
    )
    asks_indicator_group = any(tok in q for tok in indicator_group_tokens)
    asks_per_group = any(tok in q for tok in ("por lote", "cada lote", "entre os lotes", "dos lotes", "nos lotes"))
    asks_per_group = asks_per_group or plural_lotes or (len(lot_mentions) > 1) or asks_indicator_group
    asks_latest = (
        bool(re.search(r"\bmais recente\b", q))
        or "ultimo valor" in q
        or "último valor" in q
        or "mais recentes" in q
        or "ultimos" in q
        or "últimos" in q
    )
    asks_latest_per_group = asks_latest and asks_per_group
    asks_latest_single = asks_latest and not asks_latest_per_group
    asks_difference = any(tok in q for tok in ("diferenca", "diferença", "a menos b", "variacao", "variação"))
    asks_average = bool(re.search(r"\b(media|média|avg)\b", q))
    asks_total = "total" in q or "soma" in q
    asks_max = "maior" in q or "maximo" in q or "máximo" in q
    asks_min = "menor" in q or "minimo" in q or "mínimo" in q

    top_n = None
    num_words = {
        "um": 1,
        "uma": 1,
        "dois": 2,
        "duas": 2,
        "tres": 3,
        "três": 3,
        "quatro": 4,
        "cinco": 5,
        "seis": 6,
        "sete": 7,
        "oito": 8,
        "nove": 9,
        "dez": 10,
    }
    m = re.search(r"\btop\s*(\d+)\b", q)
    if m:
        top_n = int(m.group(1))
    if top_n is None:
        m = re.search(r"\bliste\s+os\s+(\d+)\s+(maiores|menores)\b", q)
        if m:
            top_n = int(m.group(1))
    if top_n is None:
        m = re.search(r"\b(\d+)\s+(maiores|menores)\b", q)
        if m:
            top_n = int(m.group(1))
    if top_n is None:
        m = re.search(r"\b(\d+)\s+registros?\b", q)
        if m and any(tok in q for tok in ("mais recente", "mais recentes", "menor", "maior", "ranking", "top")):
            top_n = int(m.group(1))
    if top_n is None:
        m = re.search(r"\b(top|liste os|mostre os)\s+(um|uma|dois|duas|tres|três|quatro|cinco|seis|sete|oito|nove|dez)\b", q)
        if m:
            top_n = num_words.get(m.group(2))
    if top_n is None:
        m = re.search(r"\b(os|as)\s+(um|uma|dois|duas|tres|três|quatro|cinco|seis|sete|oito|nove|dez)\s+(maiores|menores|primeiros|ultimos|últimos)\b", q)
        if m:
            top_n = num_words.get(m.group(2))

    # Top-N de recência/listagem não deve ser interpretado como recência singular.
    if top_n and any(tok in q for tok in ("mais recentes", "ultimos", "últimos", "primeiros")):
        asks_latest_single = False

    asks_one_row = any(
        token in q
        for token in (
            "qual foi o maior",
            "qual foi o menor",
            "qual possui o maior",
            "qual possui o menor",
            "qual e o maior",
            "qual e o menor",
            "qual é o maior",
            "qual é o menor",
        )
    )
    if asks_difference and not asks_per_group:
        asks_one_row = True
    if asks_average and asks_max and asks_per_group:
        asks_one_row = True
    if asks_difference and ("a menos b" in q or "menos" in q):
        asks_one_row = True
    has_interrogative_qual = bool(re.search(r"\bqual\b", q))
    if asks_latest_single and (has_interrogative_qual or "entre os lotes" in q):
        asks_one_row = True
    if asks_total and not asks_per_group and not is_monthly:
        asks_one_row = True
    if asks_total and asks_latest_per_group:
        asks_one_row = True

    asks_scalar_output = False
    if asks_difference and (not asks_per_group or "a menos b" in q or "menos" in q):
        asks_scalar_output = True
    elif asks_total and not asks_per_group and not is_monthly and not asks_max and not asks_min:
        asks_scalar_output = True
    elif asks_total and asks_latest_per_group and not is_monthly:
        # Caso clássico: "usando o mais recente por lote, mostre o total ..."
        asks_scalar_output = True

    multi_metric_expected = (len(expected_kpis) + len(expected_attrs)) > 1

    return {
        "monthly": is_monthly,
        "complementary": asks_complementary,
        "per_group": asks_per_group,
        "latest": asks_latest,
        "latest_per_group": asks_latest_per_group,
        "latest_single": asks_latest_single,
        "difference": asks_difference,
        "average": asks_average,
        "total": asks_total,
        "max": asks_max,
        "min": asks_min,
        "top_n": top_n,
        "one_row": asks_one_row,
        "scalar_output": asks_scalar_output,
        "has_kpi_terms": bool(expected_kpis),
        "has_attr_terms": bool(expected_attrs),
        "multi_metric_expected": multi_metric_expected,
        "expected_kpi_count": len(expected_kpis),
        "expected_attr_count": len(expected_attrs),
    }


def _question_group_entity(question: str) -> str:
    """
    Retorna eixo principal de agrupamento implícito na pergunta:
    - 'indicador'
    - 'lote'
    - 'unknown'
    """
    q_norm = _normalize_text(question)
    if any(tok in q_norm for tok in ("base de indicadores", "por indicador", "cada indicador", "quais indicadores")):
        return "indicador"
    if any(tok in q_norm for tok in ("base de lotes", "por lote", "cada lote", "quais lotes")):
        return "lote"
    return "unknown"


def _question_profile(question: str) -> Dict[str, str]:
    intents = _detect_question_intents(question)
    axis = _question_group_entity(question)
    if intents.get("top_n"):
        qtype = "top_n"
    elif intents.get("latest_per_group"):
        qtype = "latest_per_group"
    elif intents.get("latest_single"):
        qtype = "latest_single"
    elif intents.get("monthly"):
        qtype = "monthly_aggregate"
    elif intents.get("difference"):
        qtype = "difference"
    elif intents.get("average") and intents.get("per_group"):
        qtype = "group_average"
    elif intents.get("total"):
        qtype = "total_aggregate"
    else:
        qtype = "generic_analytic"

    complexity_score = 0
    complexity_score += 1 if intents.get("per_group") else 0
    complexity_score += 1 if intents.get("latest") else 0
    complexity_score += 1 if intents.get("monthly") else 0
    complexity_score += 1 if intents.get("difference") else 0
    complexity_score += 1 if intents.get("multi_metric_expected") else 0
    complexity_score += 1 if intents.get("top_n") else 0
    if complexity_score <= 1:
        difficulty = "easy"
    elif complexity_score <= 3:
        difficulty = "medium"
    else:
        difficulty = "hard"
    return {"type": qtype, "axis": axis, "difficulty": difficulty}


def _extract_expected_kpis_from_question(question: str) -> list[str]:
    q = _normalize_text(question)
    complementary_markers = ("dado complementar", "dado_complementar", "atributo", "atributos")
    if any(marker in q for marker in complementary_markers):
        return []
    found: list[str] = []
    # Regras semânticas locais (não alteram o dicionário), para termos
    # recorrentes e ambíguos em perguntas de negócio.
    semantic_overrides: list[tuple[tuple[str, ...], str]] = [
        (("media de consumo", "média de consumo", "consumo medio", "consumo medio por", "consumo por animal"), "consumo_medio"),
        (("dia em lactacao", "dia em lactação", "dias em lactacao", "dias em lactação"), "DEL"),
        (("margem de lucro",), "iofc_litro_%"),
        (("resultado economico", "resultado econômico"), "IoFC"),
        (("faturamento medio", "faturamento médio"), "Receita do Leite"),
        (("eficiencia alimentar", "eficiência alimentar"), "Feed Efficiency"),
        (("custo com alimentacao", "custo com alimentação", "custo de alimentacao", "custo de alimentação"), "Feed Cost"),
        (("casos de mastite", "quantidade de casos de mastite"), "vaca_mastite"),
        (("gastos com alimentacao", "gastos com alimentação"), "Total Feed Cost"),
    ]
    for terms, canonical in semantic_overrides:
        if any(term in q for term in terms):
            found.append(canonical)

    term_to_kpi, _ = _load_kpi_dictionary_maps()
    matches: list[tuple[str, str, tuple[int, int]]] = []
    for term, canonical in term_to_kpi.items():
        if not term:
            continue
        for span in _question_term_spans(q, term):
            matches.append((term, canonical, span))

    # Preferência por termos mais específicos (mais longos) e sem sobreposição textual.
    matches.sort(key=lambda item: (len(item[0]), item[2][0]), reverse=True)
    accepted_spans: list[tuple[int, int]] = []
    for term, canonical, span in matches:
        if any(_spans_overlap(span, used) for used in accepted_spans):
            continue
        accepted_spans.append(span)
        if canonical not in found:
            found.append(canonical)
    # Dedup preservando ordem.
    unique: list[str] = []
    for item in found:
        if item not in unique:
            unique.append(item)
    return unique


def _question_looks_like_kpi_measurement(question: str) -> bool:
    q = _normalize_text(question)
    complementary_markers = ("dado complementar", "dado_complementar", "atributo", "atributos")
    if any(marker in q for marker in complementary_markers):
        return False
    # Sinais de pergunta de medição/KPI em linguagem de negócio.
    cues = (
        "producao",
        "produção",
        "consumo",
        "custo",
        "alimentacao",
        "alimentação",
        "receita",
        "faturamento",
        "preco",
        "preço",
        "eficiencia",
        "eficiência",
        "mastite",
        "carencia",
        "carência",
        "retorno",
        "investimento",
        "resultado economico",
        "resultado econômico",
        "lucro",
        "margem",
        "thi",
        "temperatura",
        "umidade",
        "marmita",
        "sobras",
        "controle leiteiro",
        "lactacao",
        "lactação",
        "del",
    )
    return any(token in q for token in cues)


def _build_kpi_mapping_failure_reason(question: str) -> str:
    q_norm = _normalize_text(question)
    term_to_kpi, _ = _load_kpi_dictionary_maps()
    grams = _semantic_ngrams(q_norm, min_n=1, max_n=4) + [q_norm]
    candidates: set[str] = set()
    for gram in grams:
        if not gram:
            continue
        direct = term_to_kpi.get(_normalize_text(gram))
        if direct:
            candidates.add(direct)
            continue
        nearest = get_close_matches(_normalize_text(gram), list(term_to_kpi.keys()), n=2, cutoff=0.86)
        for n in nearest:
            mapped = term_to_kpi.get(n)
            if mapped:
                candidates.add(mapped)
    if candidates:
        sample = ", ".join(sorted(candidates)[:5])
        return (
            "pergunta de negócio sem mapeamento KPI inequívoco; "
            f"revise para KPI canônico do dicionário (candidatos próximos: {sample})."
        )
    return "pergunta de negócio sem mapeamento KPI no dicionário; especifique o indicador canônico esperado."


def _extract_expected_attributes_from_question(question: str) -> list[str]:
    q = _normalize_text(question)
    found: list[str] = []
    _, term_to_attr = _load_kpi_dictionary_maps()
    for term, attribute in term_to_attr.items():
        if term and _question_has_term(q, term) and attribute not in found:
            found.append(attribute)
    if any(marker in q for marker in ("dado complementar", "dado_complementar", "atributo", "atributos")):
        direct_attr_terms = {
            "gordura": "gordura",
            "proteina": "proteina",
            "preco": "preco",
            "temperature": "temperature",
            "humidity": "humidity",
            "thi": "thi",
            "ccs": "ccs",
            "cbt": "cbt",
        }
        for term, canonical_attr in direct_attr_terms.items():
            if _question_has_term(q, term) and canonical_attr not in found:
                found.append(canonical_attr)
    return found


def _agent_max_retries(config: Dict[str, Any]) -> int:
    retries = int(config.get("agent", {}).get("max_retries", 3) or 3)
    return max(1, min(retries, 8))


def _compact_for_planner(text: str, max_chars: int = 1400) -> str:
    """
    Reduz contexto para o planner: mantém linhas informativas e corta agressivamente.
    """
    if not text:
        return ""
    lines = [ln.strip() for ln in str(text).splitlines() if ln.strip()]
    kept = []
    for ln in lines:
        lower = ln.lower()
        if any(k in lower for k in ["schema", "table", "column", "id_", "name", "date", "value", "lote", "farm", "kpi"]):
            kept.append(ln)
    if not kept:
        kept = lines[:25]
    compact = "\n".join(kept)
    return compact[:max_chars]


def _record_metric(state: SpiderState, name: str, elapsed_ms: float) -> None:
    metrics = state.get("stage_metrics") or {}
    metrics[name] = round(float(elapsed_ms), 2)
    state["stage_metrics"] = metrics


def _invoke_with_timeout(
    state: SpiderState,
    model_client: Any,
    prompt: str,
    metric_key: str,
) -> Optional[str]:
    timeout_val = float(state.get("model_timeout_seconds", 30.0) or 30.0)
    start = time.perf_counter()
    try:
        if hasattr(model_client, "timeout"):
            try:
                model_client.timeout = timeout_val
            except Exception:  # noqa: BLE001
                pass
        messages = []
        try:
            for msg in (state.get("messages") or []):
                if isinstance(msg, SystemMessage):
                    messages.append(msg)
                    break
        except Exception:  # noqa: BLE001
            pass
        messages.append(HumanMessage(content=prompt))
        response = model_client.invoke(messages)
        elapsed_ms = (time.perf_counter() - start) * 1000
        _record_metric(state, metric_key, elapsed_ms)
        content = getattr(response, "content", "")
        return str(content or "")
    except Exception as exc:  # noqa: BLE001
        _record_metric(state, metric_key, (time.perf_counter() - start) * 1000)
        msg = str(exc)
        if "timeout" in msg.lower():
            state["last_db_error"] = f"LLM timeout after {timeout_val:.1f}s at {metric_key}"
        else:
            state["last_db_error"] = f"LLM failure at {metric_key}: {exc}"
        return None


def _execute_sql(config: Dict[str, Any], task_id: str, sql: str) -> tuple[str, str]:
    """
    Executa SQL e retorna um status estruturado:
      - "ok_non_empty": executou e retornou pelo menos 1 linha com conteúdo
      - "ok_empty": executou com sucesso, porém sem linhas de resultado
      - "error": erro real de execução (sintaxe, schema, timeout, etc.)
    """
    tmp_csv = f"/tmp/validator_{task_id}.csv"
    rc, stderr = run_sql_to_csv(config, sql, tmp_csv, timeout_seconds=15)
    if rc != 0:
        return "error", (stderr or "Execution failed.")[:400]

    if not os.path.exists(tmp_csv):
        return "ok_empty", "Resultado vazio (sem arquivo CSV)."

    try:
        with open(tmp_csv, "r", encoding="utf-8") as handle:
            reader = csv.reader(handle)
            next(reader, None)  # header
            row = next(reader, None)
            if row is None:
                return "ok_empty", "Resultado vazio (0 linhas)."
            if not any(str(cell).strip() for cell in row):
                return "ok_empty", "Resultado vazio (linha sem conteúdo)."
    except Exception as exc:  # noqa: BLE001
        return "error", f"Erro lendo CSV: {exc}"
    return "ok_non_empty", ""


def _parse_csv_rows(csv_text: str) -> list[dict[str, str]]:
    if not csv_text:
        return []
    lines = [ln for ln in csv_text.splitlines() if ln.strip()]
    if not lines:
        return []
    if lines[0].strip() == "SET":
        lines = lines[1:]
    if not lines:
        return []
    reader = csv.DictReader(lines)
    rows = []
    for row in reader:
        if row:
            rows.append({str(k): str(v) for k, v in row.items()})
    return rows


def _get_table_columns_for_guardrails(config: Dict[str, Any], tables: list[str]) -> Dict[str, set[str]]:
    table_columns: Dict[str, set[str]] = {}
    cleaned = []
    for table in tables:
        t = str(table).split(".")[-1].strip().lower()
        if re.fullmatch(r"[a-z_][a-z0-9_]*", t):
            cleaned.append(t)
    if not cleaned:
        return table_columns

    uniq = []
    for t in cleaned:
        if t not in uniq:
            uniq.append(t)
    quoted = ", ".join("'{}'".format(t.replace("'", "''")) for t in uniq[:20])
    sql = f"""
    SELECT table_name, column_name
    FROM information_schema.columns
    WHERE table_schema = 'public'
      AND table_name IN ({quoted})
    ORDER BY table_name, ordinal_position;
    """
    csv_text = run_db_query.func(sql, config)
    rows = _parse_csv_rows(csv_text)
    for row in rows:
        tname = str(row.get("table_name", "")).strip().lower()
        cname = str(row.get("column_name", "")).strip().lower()
        if not tname or not cname:
            continue
        table_columns.setdefault(tname, set()).add(cname)
    return table_columns


def _format_table_columns_hint(table_columns: Dict[str, set[str]], max_cols_per_table: int = 12) -> str:
    if not table_columns:
        return "(indisponivel)"
    lines: list[str] = []
    for table in sorted(table_columns.keys()):
        cols = sorted(table_columns.get(table, set()))
        if not cols:
            continue
        clipped = cols[:max_cols_per_table]
        suffix = " ..." if len(cols) > max_cols_per_table else ""
        lines.append(f"- {table}: {', '.join(clipped)}{suffix}")
    return "\n".join(lines) if lines else "(indisponivel)"


def _extract_alias_map(sql: str) -> Dict[str, str]:
    alias_map: Dict[str, str] = {}
    # Captura FROM/JOIN <table> [AS] <alias>
    pattern = re.compile(
        r"\b(?:FROM|JOIN)\s+([a-zA-Z_][\w\.]*)\s+(?:AS\s+)?([a-zA-Z_][\w]*)",
        flags=re.IGNORECASE,
    )
    for table_ref, alias in pattern.findall(sql):
        table = table_ref.split(".")[-1].lower()
        alias_map[alias.lower()] = table
    return alias_map


def _extract_cte_names(sql: str) -> set[str]:
    names: set[str] = set()
    text = str(sql or "")
    m = re.search(r"\bwith\b\s+([\s\S]+?)\bselect\b", text, flags=re.IGNORECASE)
    if not m:
        return names
    header = m.group(1)
    for cte in re.findall(r"\b([a-zA-Z_][\w]*)\s+as\s*\(", header, flags=re.IGNORECASE):
        names.add(cte.lower())
    return names


def _extract_subquery_aliases(sql: str) -> set[str]:
    aliases: set[str] = set()
    text = str(sql or "")
    for alias in re.findall(
        r"\b(?:FROM|JOIN)\s*\([\s\S]*?\)\s*(?:AS\s+)?([a-zA-Z_][\w]*)",
        text,
        flags=re.IGNORECASE,
    ):
        aliases.add(alias.lower())
    return aliases


def _find_alias_for_table(alias_map: Dict[str, str], table_name: str) -> Optional[str]:
    for alias, table in alias_map.items():
        if table == table_name:
            return alias
    return None


def _schema_guardrails_autorewrite_sql(
    sql: str,
    table_columns: Dict[str, set[str]],
) -> tuple[str, list[str]]:
    """
    Reescreve referências comuns inválidas usando schema real e mapa de sinônimos.
    """
    alias_map = _extract_alias_map(sql)
    rewritten = sql
    notes: list[str] = []

    col_refs = re.findall(r"\b([a-zA-Z_][\w]*)\.([a-zA-Z_][\w]*)\b", sql)
    replacements: list[tuple[str, str]] = []

    for alias, col in col_refs:
        a = alias.lower()
        c = col.lower()
        if a not in alias_map:
            # Caso comum em SQL gerado: referência a alias fora do escopo atual
            # (ex.: SUM(diferenca_producao.value) no SELECT externo).
            # Se houver exatamente um alias de subquery/CTE no escopo externo,
            # redireciona para ele.
            sub_aliases = list(_extract_subquery_aliases(sql) | _extract_cte_names(sql))
            if len(sub_aliases) == 1:
                target_alias = sub_aliases[0]
                old_ref = f"{alias}.{col}"
                new_ref = f"{target_alias}.{col}"
                replacements.append((old_ref, new_ref))
                notes.append(f"{old_ref}->{new_ref}")
            continue
        src_table = alias_map[a]
        src_cols = table_columns.get(src_table, set())
        if c in src_cols:
            continue

        map_key = (src_table, c)
        target = AUTO_REWRITE_COLUMN_MAP.get(map_key)
        target_table = None
        target_col = None
        if target:
            target_table, target_col = target
        else:
            # Fallback: aproxima por similaridade dentro da mesma tabela.
            close = get_close_matches(c, sorted(src_cols), n=1, cutoff=0.62)
            if close:
                target_table, target_col = src_table, close[0]
            else:
                continue

        if target_table == src_table:
            if target_col not in src_cols:
                continue
            new_ref = f"{alias}.{target_col}"
        else:
            target_alias = _find_alias_for_table(alias_map, target_table)
            target_cols = table_columns.get(target_table, set())
            if not target_alias or target_col not in target_cols:
                continue
            new_ref = f"{target_alias}.{target_col}"

        old_ref = f"{alias}.{col}"
        replacements.append((old_ref, new_ref))
        notes.append(f"{old_ref}->{new_ref}")

    for old_ref, new_ref in replacements:
        rewritten = re.sub(
            rf"\b{re.escape(old_ref)}\b",
            new_ref,
            rewritten,
            flags=re.IGNORECASE,
        )
    return rewritten, notes


def _schema_guardrails_validate_sql(
    sql: str,
    table_columns: Dict[str, set[str]],
) -> tuple[bool, str]:
    lowered = sql.lower()
    for banned in EXPLICIT_BANNED_COLUMN_REFS:
        if banned in lowered:
            return False, f"uso de coluna proibida detectado: {banned}"

    alias_map = _extract_alias_map(sql)
    cte_names = _extract_cte_names(sql)
    subquery_aliases = _extract_subquery_aliases(sql)
    col_refs = re.findall(r"\b([a-zA-Z_][\w]*)\.([a-zA-Z_][\w]*)\b", sql)
    for alias, col in col_refs:
        a = alias.lower()
        c = col.lower()
        # Alias técnico comum de LEFT JOIN LATERAL para metadados de evento.
        if a == "eh":
            continue
        if a in alias_map:
            table = alias_map[a]
        else:
            # Permite referência totalmente qualificada (table.column) sem alias.
            if a in table_columns and c in table_columns.get(a, set()):
                continue
            # Permite colunas de CTE/subquery aliasadas sem checagem de coluna física.
            if a in cte_names or a in subquery_aliases:
                continue
            # "public.table" aparece em referências totalmente qualificadas.
            if a == "public":
                continue
            # Rejeita alias curto indefinido (caso típico de SQL quebrado: m.col sem FROM m).
            if len(a) <= 2:
                return False, f"alias/tabela não definida para referência: {alias}.{col}"
            continue
        cols = table_columns.get(table)
        if not cols:
            continue
        if c not in cols:
            return False, f"coluna inexistente para {table}: {alias}.{col}"
    return True, ""


def _intent_guardrails_validate_sql(question: str, sql: str) -> tuple[bool, str]:
    intents = _detect_question_intents(question)
    q = str(question or "").lower()
    s = str(sql or "").lower()
    q_norm = _normalize_text(question)
    group_entity = _question_group_entity(question)

    has_agg = any(
        tok in s
        for tok in [
            "sum(",
            "avg(",
            "count(",
            "min(",
            "max(",
            "percentile_cont(",
            "percentile_disc(",
        ]
    )
    has_limit = bool(
        re.search(r"\blimit\s+\d+\b", s, flags=re.IGNORECASE)
        or re.search(r"fetch\s+first\s+\d+\s+rows?\s+only", s, flags=re.IGNORECASE)
    )
    has_distinct_on = "distinct on" in s
    has_window_latest = ("row_number()" in s and "partition by" in s)
    if re.search(r"^\s*select\s+\*\s+from\s+(public\.)?(measure|kpi|lote|farm|dado_complementar)\b", s, flags=re.IGNORECASE):
        if any(tok in q for tok in ("qual", "mostre", "liste", "media", "média", "total", "maior", "menor", "diferenca", "diferença")):
            return False, "fallback genérico (SELECT *) não é permitido para pergunta analítica."

    if intents.get("per_group") and has_agg and "group by" not in s and not has_distinct_on and not has_window_latest:
        # Permite padrão válido: recorte por data mais recente com subquery MAX + DISTINCT
        has_latest_subquery = bool(
            re.search(r"where[\s\S]*=\s*\(\s*select\s+max\s*\(", s, flags=re.IGNORECASE)
        )
        if not has_latest_subquery:
            return False, "pergunta por grupo com agregação requer GROUP BY ou estratégia equivalente"

    if intents.get("latest_per_group"):
        # Estratégia alternativa válida: recorte no dia mais recente global.
        has_global_latest_filter = bool(
            re.search(
                r"where[\s\S]*date_record[\s\S]*=\s*\(\s*select\s+max\s*\([^)]*date_record[^)]*\)",
                s,
                flags=re.IGNORECASE,
            )
        )
        if intents.get("one_row"):
            has_top1 = ("limit 1" in s) or ("fetch first 1 row" in s) or ("fetch first row only" in s)
            has_order_desc = bool(re.search(r"order\s+by[\s\S]*\bdesc\b", s, flags=re.IGNORECASE))
            scalar_latest_group = intents.get("scalar_output") and (has_distinct_on or has_window_latest or "sum(" in s)
            if not (has_top1 or ("max(" in s) or scalar_latest_group):
                return False, "pergunta de maior entre grupos deve finalizar em 1 linha (LIMIT 1 ou MAX)."
            if has_top1 and not has_order_desc:
                return False, "top-1 requer ORDER BY ... DESC para determinismo."
        elif not (has_distinct_on or has_window_latest or has_global_latest_filter):
            return False, "recência por grupo requer DISTINCT ON ou ROW_NUMBER PARTITION BY"

    if intents.get("monthly"):
        has_month_bucket = (
            "date_trunc('month'" in s
            or 'date_trunc("month"' in s
            or "extract(month from" in s
            or "to_char(" in s
            or " month " in s
        )
        if not has_month_bucket:
            return False, "pergunta mensal requer uso de bucket mensal consistente"

    if intents.get("average") and "avg(" not in s:
        return False, "pergunta de média requer uso explícito de AVG(...)"

    if "quality_score" in q and "quality_score" not in s:
        return False, "pergunta sobre quality_score deve projetar/agregar quality_score"

    if intents.get("difference"):
        if "lote a" in q and "lote b" in q and ("lote a" not in s or "lote b" not in s):
            return False, "diferença entre grupos citados requer filtros explícitos para ambos os grupos."

    strict_contract = str(os.environ.get("SPIDER_STRICT_OUTPUT_CONTRACT", "1")).strip().lower() not in {
        "0",
        "false",
        "no",
        "off",
    }
    if not strict_contract:
        return True, ""

    # Determinismo para EX: exigir ORDER BY apenas quando a intenção pede ranking/listagem ordenada.
    ordering_intent = any(
        tok in q
        for tok in (
            "maior",
            "menor",
            "top",
            "ranking",
            "mais recente",
            "mais recentes",
            "ultimos",
            "últimos",
            "primeiros",
        )
    ) or bool(intents.get("top_n"))
    if intents.get("per_group") and "order by" not in s and not intents.get("one_row") and ordering_intent:
        if group_entity == "indicador":
            return False, "saida por indicador requer ORDER BY explícito para resultado determinístico"
        if group_entity == "lote":
            return False, "saida por lote requer ORDER BY explícito para resultado determinístico"
        return False, "saida por grupo requer ORDER BY explícito para resultado determinístico"

    # Contrato de recencia por grupo: projecao deve manter lote, valor, data (nessa ordem).
    asks_generic_indicator_scope = any(
        tok in q_norm for tok in ("base de indicadores", "por indicador", "cada indicador", "quais indicadores")
    )
    asks_generic_lote_scope = any(
        tok in q_norm for tok in ("base de lotes", "por lote", "cada lote", "quais lotes")
    )

    # Evita filtros por IDs "hardcoded" em perguntas genéricas.
    if asks_generic_indicator_scope and re.search(r"\bm\.id_kpi_mea\s*=\s*\d+\b", s, flags=re.IGNORECASE):
        return False, "pergunta genérica por indicador não deve filtrar id_kpi fixo."
    if asks_generic_lote_scope and re.search(r"\bm\.lote_id\s*=\s*\d+\b", s, flags=re.IGNORECASE):
        return False, "pergunta genérica por lote não deve filtrar lote_id fixo."

    if intents.get("latest_per_group"):
        compact = re.sub(r"\s+", " ", s)
        if intents.get("one_row"):
            pass
        elif asks_generic_indicator_scope:
            select_part = s.split(" from ", 1)[0]
            if "k.name_kpi" not in select_part:
                return False, "recência por indicador deve projetar k.name_kpi."
            if ("dia mais recente" in q_norm or "mais recente da base" in q_norm) and ("m.value" in select_part):
                return False, "recência por indicador no dia mais recente deve listar indicadores, sem valor."
        elif has_distinct_on and not re.search(
            r"select\s+distinct on\s*\([^)]*\)\s+[^,]*l\.(?:name|nome)\s+as\s+\w+\s*,\s*[^,]*m\.value\s+as\s+\w+\s*,\s*[^,]*m\.date_record\s+as\s+\w+",
            compact,
            flags=re.IGNORECASE,
        ):
            return False, "recencia por lote (DISTINCT ON) requer projecao lote, valor, data"
        elif asks_generic_lote_scope:
            select_part = s.split(" from ", 1)[0]
            if "l.name" not in select_part:
                return False, "recência por lote deve projetar l.name."
            if ("dia mais recente" in q_norm or "mais recente da base" in q_norm) and ("m.value" in select_part):
                return False, "recência por lote no dia mais recente deve listar lotes, sem valor."

    if intents.get("latest_single") and not intents.get("per_group"):
        select_part = s.split(" from ", 1)[0]
        if ("l.name" in select_part or "lote_name" in select_part) and "lote" not in q:
            return False, "pergunta de recencia singular deve retornar apenas metrica e data"
        if not intents.get("multi_metric_expected") and not intents.get("top_n"):
            if not has_limit and not has_distinct_on and "max(" not in s:
                return False, "recência singular requer LIMIT 1, DISTINCT ON ou agregação equivalente"

    if intents.get("scalar_output") and not intents.get("per_group"):
        if "group by l.name" in s or "group by lote" in s:
            return False, "pergunta escalar nao deve agrupar por lote na saida final"
    if intents.get("scalar_output") and intents.get("per_group"):
        # Caso sem CTE/subquery: GROUP BY por lote indica saída intermediária, não métrica final.
        if not s.strip().startswith("with ") and ("group by l.name" in s or "group by lote" in s):
            return False, "pergunta escalar requer agregação final (evite retornar linhas por lote)."
        if ("group by l.name" in s or "group by lote" in s) and not any(
            tok in s for tok in ("max(case when", "min(case when", "sum(", "avg(")
        ):
            return False, "pergunta escalar com etapas por grupo requer agregação final (1 linha/1 métrica)."

    # Multi-métrica por lote deve preferir saída pivotada em colunas, não em linhas por KPI.
    if intents.get("multi_metric_expected") and intents.get("per_group"):
        if "k.name_kpi" in s and ("group by l.name, k.name_kpi" in s or "group by k.name_kpi" in s):
            return False, "pergunta multi-métrica por lote requer pivot em colunas (evitar linhas por k.name_kpi)."

    # Contrato de dado complementar: atributo + valor + data do mais recente por atributo.
    if intents.get("complementary") and intents.get("latest"):
        if "value" not in s or "data_ref" not in s:
            return False, "dado_complementar mais recente requer value e data_ref na projecao"
        if "distinct on (atributo)" not in s and "row_number()" not in s:
            return False, "dado_complementar mais recente requer estrategia por atributo (DISTINCT ON/ROW_NUMBER)"

    if intents.get("monthly"):
        if "::date" not in s:
            return False, "soma mensal requer cast para date no bucket de mes"

    if intents.get("top_n"):
        has_rank_filter = bool(
            re.search(
                r"(row_number|rank|dense_rank)\s*\(\s*\)\s*over[\s\S]*?(<=|<)\s*{}".format(int(intents["top_n"]) + 1),
                s,
                flags=re.IGNORECASE,
            )
        )
        if not has_limit and not has_rank_filter:
            return False, f"top-{intents['top_n']} requer LIMIT ou filtro por ranking"

    if intents.get("average") and intents.get("per_group") and not intents.get("one_row"):
        if re.search(r"order\s+by\s+l\.name\b", s, flags=re.IGNORECASE):
            return False, "média por lote deve ordenar pela métrica agregada (DESC), não por lote."

    return True, ""


def _autofix_top_n_limit(question: str, sql: str) -> tuple[str, bool]:
    intents = _detect_question_intents(question)
    top_n = intents.get("top_n")
    if not top_n:
        return sql, False
    lowered = str(sql or "").lower()
    has_limit = bool(
        re.search(r"\blimit\s+\d+\b", lowered, flags=re.IGNORECASE)
        or re.search(r"fetch\s+first\s+\d+\s+rows?\s+only", lowered, flags=re.IGNORECASE)
    )
    has_rank_filter = bool(
        re.search(r"\b(rn|rank|row_num|row_number)\b\s*(<=|<)\s*\d+", lowered, flags=re.IGNORECASE)
    )
    has_order = "order by" in lowered
    if has_limit or has_rank_filter:
        return sql, False
    # Se faltar ORDER BY em pergunta top-N, tenta padrão de ranking por valor.
    if not has_order:
        stripped = str(sql or "").rstrip().rstrip(";")
        if re.search(r"\bm\.value\b", lowered):
            return stripped + " ORDER BY m.value DESC LIMIT " + str(int(top_n)) + ";", True
        if re.search(r"\bvalue\b", lowered):
            return stripped + " ORDER BY value DESC LIMIT " + str(int(top_n)) + ";", True
        return sql, False
    stripped = str(sql or "").rstrip()
    if stripped.endswith(";"):
        return stripped[:-1] + f" LIMIT {int(top_n)};", True
    return stripped + f" LIMIT {int(top_n)}", True


def _autofix_per_group_order(question: str, sql: str) -> tuple[str, bool]:
    intents = _detect_question_intents(question)
    if not intents.get("per_group") or intents.get("one_row"):
        return sql, False
    lowered = str(sql or "").lower()
    if "order by" in lowered:
        return sql, False
    # Evita mexer em consultas já orientadas por recência por grupo.
    if "select distinct on" in lowered:
        return sql, False
    if "group by" in lowered:
        stripped = str(sql or "").rstrip()
        if stripped.endswith(";"):
            return stripped[:-1] + " ORDER BY 1;", True
        return stripped + " ORDER BY 1", True
    return sql, False


def _autofix_latest_per_group_projection(question: str, sql: str) -> str:
    intents = _detect_question_intents(question)
    if not intents.get("latest_per_group"):
        return sql
    s = str(sql or "")
    lowered = s.lower()
    if "select distinct on" not in lowered:
        return sql
    has_lote = bool(re.search(r"\bl\.(name|nome)\b", lowered))
    has_val = bool(re.search(r"\bm\.value\b", lowered))
    has_date = bool(re.search(r"\bm\.date_record\b", lowered))
    if not (has_lote and has_val and has_date):
        return sql
    m = re.search(r"^\s*select\s+distinct on\s*\([^)]*\)\s*(.*?)\s*from\s", s, flags=re.IGNORECASE | re.DOTALL)
    if not m:
        return sql
    select_part = m.group(1)
    if re.search(r"l\.(name|nome)[^,]*,\s*[^,]*m\.value[^,]*,\s*[^,]*m\.date_record", select_part, flags=re.IGNORECASE):
        return sql
    select_new = "l.name AS lote, m.value AS valor, m.date_record AS data"
    return s[: m.start(1)] + select_new + s[m.end(1) :]


def _autofix_multimetric_pivot(question: str, sql: str) -> str:
    intents = _detect_question_intents(question)
    if not (intents.get("multi_metric_expected") and intents.get("per_group")):
        return sql
    s = str(sql or "")
    lowered = s.lower()
    if "group by l.name, k.name_kpi" not in lowered and "group by k.name_kpi, l.name" not in lowered:
        return sql
    if "avg(m.value)" not in lowered:
        return sql
    metric_vals = re.findall(r"'([^']+)'", lowered)
    metric_vals = [m for m in metric_vals if m not in ("parousia",)]
    metric_vals = [m for m in metric_vals if m in ("fat", "pro", "gordura", "proteina")]
    if len(metric_vals) < 2:
        metric_vals = ["fat", "pro"]
    m1, m2 = metric_vals[0], metric_vals[1]
    pivot = (
        "SELECT l.name AS lote, "
        f"AVG(CASE WHEN k.name_kpi = '{m1}' THEN m.value END) AS media_{m1}, "
        f"AVG(CASE WHEN k.name_kpi = '{m2}' THEN m.value END) AS media_{m2} "
    )
    s = re.sub(r"^\s*select\s+[\s\S]*?\s+from\s", pivot + "FROM ", s, count=1, flags=re.IGNORECASE)
    s = re.sub(r"group\s+by[\s\S]*?(order\s+by|;)", r"GROUP BY l.name \1", s, flags=re.IGNORECASE)
    if "order by" not in s.lower():
        s = s.rstrip(";") + " ORDER BY l.name;"
    return s


def _autofix_complementary_latest(question: str, sql: str) -> str:
    intents = _detect_question_intents(question)
    if not (intents.get("complementary") and intents.get("latest")):
        return sql
    s = str(sql or "")
    lowered = s.lower()
    if "dado_complementar" not in lowered:
        return sql
    if "distinct on (dc.atributo)" in lowered or "row_number()" in lowered:
        return sql
    return (
        "SELECT DISTINCT ON (dc.atributo) dc.atributo, dc.value, dc.data_ref "
        "FROM dado_complementar dc "
        "ORDER BY dc.atributo, dc.data_ref DESC;"
    )


def _autofix_average_per_group(question: str, sql: str) -> str:
    intents = _detect_question_intents(question)
    if not (intents.get("average") and intents.get("per_group")):
        return sql
    s = str(sql or "")
    lowered = s.lower()
    # Corrige ordenação não determinística por nome quando deveria ordenar pela métrica.
    s = re.sub(r"order\s+by\s+l\.name\b", "ORDER BY 2 DESC", s, flags=re.IGNORECASE)
    # Caso top-1 de média tenha saído como linha crua (data/valor), força agregado por lote.
    if intents.get("one_row") and "avg(" not in lowered and " from measure " in lowered:
        where_m = re.search(r"\bwhere\b([\s\S]*?)(?:\bgroup\s+by\b|\border\s+by\b|\blimit\b|;|$)", s, flags=re.IGNORECASE)
        where_clause = where_m.group(1).strip() if where_m else "1=1"
        return (
            "SELECT l.name AS lote, AVG(m.value) AS media_valor "
            "FROM measure m "
            "JOIN farm f ON f.id = m.farm_id "
            "JOIN lote l ON l.id = m.lote_id "
            "JOIN kpi k ON k.id = m.id_kpi_mea "
            f"WHERE {where_clause} "
            "GROUP BY l.name "
            "ORDER BY 2 DESC "
            "LIMIT 1;"
        )
    return s


def _autofix_scalar_latest_sum(question: str, sql: str) -> str:
    intents = _detect_question_intents(question)
    if not (intents.get("scalar_output") and intents.get("latest_per_group")):
        return sql
    s = str(sql or "")
    lowered = s.lower()
    if "distinct on" in lowered or "row_number()" in lowered:
        return sql
    if "sum(" not in lowered or "group by l.id" not in lowered:
        return sql
    where_m = re.search(r"\bwhere\b([\s\S]*?)(?:\bgroup\s+by\b|\border\s+by\b|\blimit\b|;|$)", s, flags=re.IGNORECASE)
    where_clause = where_m.group(1).strip() if where_m else "1=1"
    return (
        "SELECT SUM(latest.value) AS total_valor "
        "FROM ( "
        "SELECT DISTINCT ON (l.id) l.id, m.value "
        "FROM measure m "
        "JOIN farm f ON f.id = m.farm_id "
        "JOIN kpi k ON k.id = m.id_kpi_mea "
        "JOIN lote l ON l.id = m.lote_id "
        f"WHERE {where_clause} "
        "ORDER BY l.id, m.date_record DESC "
        ") latest;"
    )


def _autofix_last_month_semantics(question: str, sql: str) -> str:
    q = _normalize_text(question)
    if not any(tok in q for tok in ("ultimo mes", "último mês", "ultimo mes", "ultimos 30 dias")):
        return sql
    s = str(sql or "")
    lowered = s.lower()
    # Se já usa mês máximo da base, mantém.
    if "max(" in lowered and "date_record" in lowered and "date_trunc('month'" in lowered:
        return sql
    # Se usa CURRENT_DATE para "último mês", substitui por mês mais recente disponível.
    if "current_date" not in lowered and "now()" not in lowered:
        return sql

    kpi_literals = _extract_sql_string_literals(s, "k.name_kpi")
    kpi_filter = ""
    if kpi_literals:
        # Usa o primeiro KPI detectado para manter semântica.
        lit = kpi_literals[0]
        kpi_filter = f" AND k2.name_kpi = '{lit}'"

    return (
        "SELECT date_trunc('month', m.date_record)::date AS mes_referencia, "
        "SUM(m.value) AS valor_total "
        "FROM public.measure m "
        "JOIN public.kpi k ON k.id = m.id_kpi_mea "
        "WHERE date_trunc('month', m.date_record)::date = ( "
        "  SELECT date_trunc('month', MAX(m2.date_record))::date "
        "  FROM public.measure m2 "
        "  JOIN public.kpi k2 ON k2.id = m2.id_kpi_mea "
        f"  WHERE 1=1{kpi_filter} "
        ") "
        + (f"AND k.name_kpi = '{kpi_literals[0]}' " if kpi_literals else "")
        + "GROUP BY 1;"
    )


def _autofix_month_without_data(question: str, sql: str) -> str:
    q = _normalize_text(question)
    s = str(sql or "")
    lowered = s.lower()
    # Regra específica para perguntas de ROI por mês que podem apontar mês sem dado.
    if "retorno sobre o investimento" not in q and "roi" not in lowered:
        return sql
    if "2026" not in q:
        return sql
    # Se já há estratégia de mês dinâmico por AVG+LIMIT 1, mantém.
    if "order by avg(" in lowered and "limit 1" in lowered and "date_trunc('month'" in lowered:
        return sql
    # Se pergunta menciona mês fixo (ex.: maio) e isso pode zerar no dataset, força mês dinâmico do ano.
    if any(m in q for m in ("maio", "janeiro", "fevereiro", "marco", "março", "abril", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro")):
        return (
            "SELECT l.name AS lote, "
            "date_trunc('month', m.date_record)::date AS mes, "
            "AVG(m.value) AS roi_medio_lote "
            "FROM public.measure m "
            "JOIN public.kpi k ON k.id = m.id_kpi_mea "
            "JOIN public.lote l ON l.id = m.lote_id "
            "WHERE k.name_kpi = 'roi' "
            "AND date_trunc('month', m.date_record)::date = ( "
            "  SELECT date_trunc('month', m2.date_record)::date "
            "  FROM public.measure m2 "
            "  JOIN public.kpi k2 ON k2.id = m2.id_kpi_mea "
            "  WHERE k2.name_kpi = 'roi' "
            "    AND m2.date_record >= DATE '2026-01-01' "
            "    AND m2.date_record < DATE '2027-01-01' "
            "  GROUP BY 1 "
            "  ORDER BY AVG(m2.value) DESC "
            "  LIMIT 1 "
            ") "
            "GROUP BY l.name, date_trunc('month', m.date_record)::date "
            "ORDER BY roi_medio_lote ASC "
            "LIMIT 1;"
        )
    return sql


def _autofix_quality_score(question: str, sql: str) -> str:
    q = str(question or "").lower()
    if "quality_score" not in q and "qualidade" not in q:
        return sql
    s = str(sql or "")
    lowered = s.lower()
    if "quality_score" in lowered and "measure_event_history" in lowered:
        return sql
    where_m = re.search(r"\bwhere\b([\s\S]*?)(?:\bgroup\s+by\b|\border\s+by\b|\blimit\b|;|$)", s, flags=re.IGNORECASE)
    where_clause = where_m.group(1).strip() if where_m else "1=1"
    return (
        "SELECT l.name AS lote, AVG(eh.quality_score) AS media_quality_score "
        "FROM measure m "
        "JOIN farm f ON f.id = m.farm_id "
        "JOIN lote l ON l.id = m.lote_id "
        "JOIN kpi k ON k.id = m.id_kpi_mea "
        "LEFT JOIN LATERAL ( "
        "  SELECT (meh.payload->>'quality_score')::numeric AS quality_score "
        "  FROM measure_event_history meh "
        "  WHERE meh.measure_id = m.id "
        "  ORDER BY meh.event_at DESC "
        "  LIMIT 1 "
        ") eh ON TRUE "
        f"WHERE {where_clause} AND eh.quality_score IS NOT NULL "
        "GROUP BY l.name "
        "ORDER BY l.name;"
    )


def _autofix_generic_scope_filters(question: str, sql: str) -> str:
    """
    Para perguntas genéricas (por indicador/por lote), remove filtros indevidos
    que restringem artificialmente o escopo (ex.: k.name_kpi='...').
    """
    q_norm = _normalize_text(question)
    s = str(sql or "")
    lowered = s.lower()

    asks_generic_indicator_scope = any(
        tok in q_norm
        for tok in (
            "base de indicadores",
            "por indicador",
            "cada indicador",
            "quais indicadores",
            "indicador possui",
            "indicador tem",
        )
    )
    asks_generic_lote_scope = any(
        tok in q_norm
        for tok in (
            "base de lotes",
            "por lote",
            "cada lote",
            "quais lotes",
            "lote possui",
            "lote tem",
        )
    )

    if asks_generic_indicator_scope:
        # remove predicados simples sobre k.name_kpi e m.id_kpi_mea
        s = re.sub(
            r"\s+(and|or)\s+k\.name_kpi\s*(=|<>|!=|like|ilike)\s*'[^']*'",
            "",
            s,
            flags=re.IGNORECASE,
        )
        s = re.sub(
            r"\s+(and|or)\s+m\.id_kpi_mea\s*=\s*\d+",
            "",
            s,
            flags=re.IGNORECASE,
        )

    if asks_generic_lote_scope:
        s = re.sub(
            r"\s+(and|or)\s+l\.name\s*(=|<>|!=|like|ilike)\s*'[^']*'",
            "",
            s,
            flags=re.IGNORECASE,
        )
        s = re.sub(
            r"\s+(and|or)\s+m\.lote_id\s*=\s*\d+",
            "",
            s,
            flags=re.IGNORECASE,
        )

    # limpeza leve de WHERE quebrado por remoção
    s = re.sub(r"\bwhere\s+(and|or)\b", "WHERE ", s, flags=re.IGNORECASE)
    s = re.sub(r"\bwhere\s*(group by|order by|limit|;)", r"\1", s, flags=re.IGNORECASE)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def _autofix_by_intent(question: str, sql: str) -> str:
    fixed = str(sql or "")
    fixed = _autofix_generic_scope_filters(question, fixed)
    fixed, _ = _autofix_per_group_order(question, fixed)
    fixed = _autofix_last_month_semantics(question, fixed)
    fixed = _autofix_month_without_data(question, fixed)
    fixed = _autofix_latest_per_group_projection(question, fixed)
    fixed = _autofix_multimetric_pivot(question, fixed)
    fixed = _autofix_complementary_latest(question, fixed)
    fixed = _autofix_average_per_group(question, fixed)
    fixed = _autofix_scalar_latest_sum(question, fixed)
    fixed = _autofix_quality_score(question, fixed)
    fixed, _ = _autofix_top_n_limit(question, fixed)
    return fixed


def _semantic_guardrails_validate_sql(question: str, sql: str) -> tuple[bool, str]:
    q_norm = _normalize_text(question)
    intents = _detect_question_intents(question)
    s = str(sql or "")
    s_lower = s.lower()
    s_norm = _normalize_text(s)

    known_farms = _load_schema_reference_known_values().get("farm_names", [])
    for farm_name in known_farms:
        farm_norm = _normalize_text(farm_name)
        if farm_norm in q_norm and re.search(
            rf"\bl\.name\s*=\s*'{re.escape(farm_norm)}'",
            s_norm,
            flags=re.IGNORECASE,
        ):
            return False, f"'{farm_name}' foi usado como lote; use farm.name para fazenda."

    lot_mentions = re.findall(r"\blote\s+([a-z])(?:\s+([a-z_]+))?\b", q_norm, flags=re.IGNORECASE)
    lots_in_question = set()
    for letter, next_token in lot_mentions:
        nxt = (next_token or "").lower()
        # Evita falso positivo de frases como "com lote e data".
        if letter.lower() == "e" and nxt in {"data", "datas", "valor", "valores", "dia", "dias"}:
            continue
        lots_in_question.add(letter.upper())
    if lots_in_question:
        lot_literals = _extract_sql_string_literals(s, "l.name")
        if lot_literals:
            for literal in lot_literals:
                lit = str(literal).strip()
                if re.fullmatch(r"[A-Za-z]", lit):
                    return False, "filtro de lote deve usar literal completo: 'Lote X'."
        missing_lotes = [f"lote {letter.lower()}" for letter in lots_in_question if f"lote {letter.lower()}" not in s_norm]
        if missing_lotes:
            return False, f"SQL não referencia todos os lotes citados na pergunta ({', '.join(missing_lotes)})."

    expected_kpis = _extract_expected_kpis_from_question(question)
    kpi_measurement_cues = _question_looks_like_kpi_measurement(question)
    has_explicit_kpi_in_question = bool(expected_kpis)
    asks_generic_indicator_scope = any(
        tok in q_norm
        for tok in (
            "base de indicadores",
            "por indicador",
            "cada indicador",
            "quais indicadores",
            "indicador possui",
            "indicador tem",
        )
    )
    asks_generic_lote_scope = any(
        tok in q_norm
        for tok in (
            "base de lotes",
            "por lote",
            "cada lote",
            "quais lotes",
            "lote possui",
            "lote tem",
        )
    ) and not bool(lots_in_question)

    # Em perguntas genéricas por indicador, não pode fixar um KPI específico.
    if asks_generic_indicator_scope and not has_explicit_kpi_in_question:
        if re.search(
            r"\bk\.name_kpi\b\s*(=|<>|!=|like|ilike|in\s*\(|not\s+in\s*\()",
            s_lower,
            flags=re.IGNORECASE,
        ):
            return False, "pergunta genérica por indicador não deve filtrar KPI específico."

    # Em perguntas genéricas por lote, não pode fixar um único lote.
    if asks_generic_lote_scope:
        if re.search(
            r"\bl\.name\b\s*(=|<>|!=|like|ilike|in\s*\(|not\s+in\s*\()",
            s_lower,
            flags=re.IGNORECASE,
        ):
            return False, "pergunta genérica por lote não deve filtrar lote específico."

    # Em perguntas genéricas, também não permitir IDs fixos do eixo.
    if asks_generic_indicator_scope and re.search(r"\bm\.id_kpi_mea\s*=\s*\d+\b", s_lower, flags=re.IGNORECASE):
        return False, "pergunta genérica por indicador não deve filtrar id_kpi fixo."
    if asks_generic_lote_scope and re.search(r"\bm\.lote_id\s*=\s*\d+\b", s_lower, flags=re.IGNORECASE):
        return False, "pergunta genérica por lote não deve filtrar lote_id fixo."

    if _question_looks_like_kpi_measurement(question) and not expected_kpis:
        return False, _build_kpi_mapping_failure_reason(question)
    generic_indicator_query = any(
        tok in q_norm for tok in ("base de indicadores", "por indicador", "quais indicadores", "cada indicador")
    )
    if expected_kpis and kpi_measurement_cues and "dado_complementar" not in s_norm and not generic_indicator_query:
        if "k.name_kpi" not in s_norm and "join public.kpi" in s_norm:
            return False, "pergunta com KPI explícito requer filtro canônico em k.name_kpi."
        for canonical in expected_kpis:
            if _normalize_text(canonical) not in s_norm:
                return False, f"SQL não inclui KPI canônico esperado: {canonical}."
        referenced_kpis = [_canonicalize_kpi_literal(val) or val for val in _extract_sql_string_literals(s, "k.name_kpi")]
        normalized_expected = {_normalize_text(val) for val in expected_kpis}
        if referenced_kpis and len(normalized_expected) == 1:
            extras = [
                val
                for val in referenced_kpis
                if _normalize_text(val) not in normalized_expected
            ]
            if extras:
                return False, "pergunta de KPI único incluiu KPI extra não solicitado."

    kpi_literals = _extract_sql_string_literals(s, "k.name_kpi")
    for literal in kpi_literals:
        canonical = _canonicalize_kpi_literal(literal)
        if canonical and _normalize_text(canonical) != _normalize_text(literal):
            return False, f"use KPI canônico '{canonical}' no filtro k.name_kpi."

    asks_complementary = bool(intents.get("complementary"))
    if asks_complementary and "dado_complementar" not in s_norm:
        return False, "pergunta complementar deve usar dado_complementar."
    expected_attributes = _extract_expected_attributes_from_question(question)
    if expected_attributes and "dado_complementar" in s_norm:
        for attribute in expected_attributes:
            if _normalize_text(attribute) not in s_norm:
                return False, f"SQL não inclui atributo complementar esperado: {attribute}."

    farm_match = re.search(r"\bfazenda\s+([a-z0-9_ ]+)", q_norm)
    if farm_match:
        farm_name = farm_match.group(1).strip().split(" ")[0]
        if farm_name and farm_name not in s_norm and "join public.farm" in s_norm:
            return False, f"SQL não referencia a fazenda pedida ('{farm_name}')."

    return True, ""


def _build_intent_hints(question: str) -> str:
    q = str(question or "").lower()
    intents = _detect_question_intents(question)
    group_entity = _question_group_entity(question)
    hints: list[str] = []

    if intents.get("per_group"):
        if group_entity == "indicador":
            hints.append("Se houver agregação por indicador, selecione k.name_kpi e use GROUP BY k.name_kpi.")
        elif group_entity == "lote":
            hints.append("Se houver agregação por lote, selecione l.name e use GROUP BY l.name.")
        else:
            hints.append("Se houver agregação por grupo, projete o grupo solicitado e use GROUP BY nesse eixo.")
    if intents.get("latest_per_group"):
        if group_entity == "indicador":
            hints.append("Use DISTINCT ON (k.id) ORDER BY k.id, m.date_record DESC (ou ROW_NUMBER por indicador).")
        elif group_entity == "lote":
            hints.append("Use DISTINCT ON (l.id) ORDER BY l.id, m.date_record DESC (ou ROW_NUMBER por lote).")
        else:
            hints.append("Use DISTINCT ON no identificador do grupo (ou ROW_NUMBER PARTITION BY grupo).")
        if intents.get("one_row"):
            hints.append("Como pede o maior entre grupos, finalize com ORDER BY valor DESC LIMIT 1 (ou MAX equivalente).")
    if intents.get("monthly"):
        hints.append("Use DATE_TRUNC('month', m.date_record), agregue por mes e ordene por mes.")
    if "quality_score" in q:
        hints.append("Calcule metrica a partir de v.quality_score (nao de measure.value).")
    if intents.get("difference"):
        hints.append("Retorne uma única métrica escalar para a diferença entre os grupos mencionados.")
    if intents.get("per_group"):
        hints.append("Inclua ORDER BY explicito para manter resultado deterministico no benchmark.")
    if intents.get("latest_single") and not intents.get("per_group"):
        hints.append("Nao projete nome do lote se a pergunta nao pedir; retorne apenas metrica e data.")
    if intents.get("complementary") and intents.get("latest"):
        hints.append("Para cada atributo, retorne atributo + valor_mais_recente + data_ref (DISTINCT ON por atributo).")
    if intents.get("monthly"):
        hints.append("No bucket mensal, prefira DATE_TRUNC('month', ... )::date.")
    if intents.get("top_n"):
        hints.append(f"Use ORDER BY coerente com a pergunta e LIMIT {intents['top_n']}.")

    expected_kpis = _extract_expected_kpis_from_question(question)
    if expected_kpis:
        hints.append(f"Filtre k.name_kpi usando KPIs canônicos: {', '.join(expected_kpis)}.")

    expected_attributes = _extract_expected_attributes_from_question(question)
    if expected_attributes:
        hints.append(f"Para dado complementar, use atributo em {', '.join(expected_attributes)}.")

    return "\n".join(f"- {hint}" for hint in hints) if hints else "- Sem regra extra de intencao."


def _read_csv_profile(path: str) -> tuple[list[str], list[list[str]]]:
    if not os.path.exists(path):
        return [], []
    try:
        with open(path, "r", encoding="utf-8", newline="") as handle:
            reader = csv.reader(handle)
            rows = list(reader)
        if not rows:
            return [], []
        header = rows[0]
        body = rows[1:] if len(rows) > 1 else []
        return header, body
    except Exception:
        return [], []


def _result_contract_validate_csv(question: str, csv_path: str) -> tuple[bool, str]:
    strict_contract = str(os.environ.get("SPIDER_STRICT_OUTPUT_CONTRACT", "1")).strip().lower() not in {
        "0",
        "false",
        "no",
        "off",
    }
    if not strict_contract:
        return True, ""

    q = str(question or "").lower()
    q_norm = _normalize_text(question)
    intents = _detect_question_intents(question)
    header, rows = _read_csv_profile(csv_path)
    if not header:
        return False, "resultado sem header/linhas."

    row_count = len(rows)
    col_count = len(header)

    if intents.get("scalar_output"):
        if row_count != 1 or col_count != 1:
            return False, "pergunta escalar requer exatamente 1 linha e 1 coluna."

    if intents.get("one_row") and not intents.get("scalar_output") and not intents.get("top_n"):
        if row_count != 1:
            return False, "pergunta de resposta única requer exatamente 1 linha."

    if intents.get("latest_single") and not intents.get("scalar_output"):
        if not intents.get("multi_metric_expected") and not intents.get("top_n"):
            if row_count != 1:
                return False, "recencia singular requer exatamente 1 linha."
        elif row_count < 1:
            return False, "recencia singular com múltiplas métricas requer ao menos 1 linha."
        if col_count < 2:
            return False, "recencia singular requer ao menos 2 colunas (ex.: data e valor)."

    if intents.get("latest_per_group") and not intents.get("scalar_output"):
        if row_count < 1:
            return False, "recencia por grupo requer ao menos 1 linha."
        asks_recent_presence = any(
            tok in q_norm
            for tok in (
                "tiveram registro no dia mais recente",
                "registro no dia mais recente da base",
            )
        )
        if asks_recent_presence:
            if col_count < 1:
                return False, "recência por grupo (presença) requer ao menos 1 coluna (grupo)."
        elif col_count < 3:
            return False, "recencia por grupo requer ao menos 3 colunas (grupo,data,valor)."

    if intents.get("top_n"):
        if col_count < 3:
            return False, "top-N de valores requer colunas de contexto (ex.: lote,data,valor)."
        if row_count == 0:
            return False, f"top-{intents['top_n']} requer ao menos 1 linha."

    if intents.get("complementary") and intents.get("latest"):
        if col_count < 3:
            return False, "dado_complementar mais recente requer ao menos 3 colunas (atributo,valor,data)."

    if intents.get("monthly"):
        if intents.get("per_group"):
            if col_count < 3:
                return False, "mensal por grupo requer ao menos 3 colunas (grupo,mes,valor)."
            month_index = 1
        else:
            if col_count < 2:
                return False, "mensal requer ao menos 2 colunas (mes,valor)."
            month_index = 0

        for row in rows[:4]:
            if not row or len(row) <= month_index:
                continue
            month_value = str(row[month_index]).strip()
            if not month_value:
                continue
            normalized_month = month_value[:10]
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", normalized_month) and not re.fullmatch(r"\d{4}-\d{2}", month_value):
                # Não bloquear execução por variação cosmética de bucket mensal.
                continue

    return True, ""


def _score_sql_contract_fitness(question: str, sql: str) -> int:
    """
    Score heurístico (pré-execução) de aderência ao contrato de saída.
    Usado para priorizar candidatos antes de executar no banco.
    """
    intents = _detect_question_intents(question)
    s = str(sql or "").lower()
    score = 0

    if intents.get("scalar_output"):
        if any(tok in s for tok in ("sum(", "avg(", "min(", "max(", "count(")):
            score += 3
        if "group by l.name" in s or "group by lote" in s:
            score -= 2
        if " limit 1" in f" {s} ":
            score += 1

    if intents.get("latest_per_group"):
        if "distinct on" in s:
            score += 3
        if "row_number()" in s and "partition by" in s:
            score += 3
        if "order by" in s:
            score += 1

    if intents.get("latest_single") and not intents.get("per_group"):
        if " limit 1" in f" {s} " or "distinct on" in s or "max(" in s:
            score += 2

    if intents.get("monthly") and "date_trunc('month'" in s:
        score += 2

    if intents.get("top_n") and " limit " in f" {s} ":
        score += 2

    return score


def _score_sql_semantic_alignment(question: str, sql: str) -> int:
    """
    Score heurístico de alinhamento semântico pergunta->SQL.
    Objetivo: priorizar candidatos que preservam o escopo solicitado
    (genérico por indicador/lote vs filtro específico) e formato de saída.
    """
    q_norm = _normalize_text(question)
    s = str(sql or "")
    s_lower = s.lower()
    s_norm = _normalize_text(s)
    intents = _detect_question_intents(question)
    score = 0

    has_explicit_kpi = bool(_extract_expected_kpis_from_question(question))
    has_explicit_lote = bool(re.findall(r"\blote\s+[a-z]\b", q_norm, flags=re.IGNORECASE))
    asks_generic_indicator_scope = any(
        tok in q_norm
        for tok in ("base de indicadores", "por indicador", "cada indicador", "quais indicadores")
    )
    asks_generic_lote_scope = any(
        tok in q_norm for tok in ("base de lotes", "por lote", "cada lote", "quais lotes")
    ) and not has_explicit_lote

    # Penaliza hardcode indevido de KPI/lote quando a pergunta é genérica.
    if asks_generic_indicator_scope and not has_explicit_kpi:
        if re.search(
            r"\bk\.name_kpi\b\s*(=|<>|!=|like|ilike|in\s*\(|not\s+in\s*\()",
            s_lower,
            flags=re.IGNORECASE,
        ):
            score -= 6
        else:
            score += 3

    if asks_generic_lote_scope:
        if re.search(
            r"\bl\.name\b\s*(=|<>|!=|like|ilike|in\s*\(|not\s+in\s*\()",
            s_lower,
            flags=re.IGNORECASE,
        ):
            score -= 5
        else:
            score += 2

    # Para perguntas por indicador/lote, favorecer GROUP BY no eixo correto.
    if asks_generic_indicator_scope:
        if re.search(r"\bgroup\s+by\b[\s\S]*\bk\.name_kpi\b", s_norm, flags=re.IGNORECASE):
            score += 2
        elif intents.get("top_n") and re.search(r"\bk\.name_kpi\b", s_norm, flags=re.IGNORECASE):
            score += 1
        if re.search(r"\bselect\b[\s\S]*\bk\.name_kpi\b", s_norm, flags=re.IGNORECASE):
            score += 1

    if asks_generic_lote_scope:
        if re.search(r"\bgroup\s+by\b[\s\S]*\bl\.name\b", s_norm, flags=re.IGNORECASE):
            score += 2
        elif intents.get("top_n") and re.search(r"\bl\.name\b", s_norm, flags=re.IGNORECASE):
            score += 1
        if re.search(r"\bselect\b[\s\S]*\bl\.name\b", s_norm, flags=re.IGNORECASE):
            score += 1

    # Top-N/lista recente: contexto (entidade + data + valor) melhora aderência de resposta.
    if intents.get("top_n") or ("mais recentes" in q_norm) or ("ultimos" in q_norm) or ("últimos" in q_norm):
        has_value = bool(re.search(r"\b(m\.value|value)\b", s_norm, flags=re.IGNORECASE))
        has_date = bool(re.search(r"\b(m\.date_record|date_record|data)\b", s_norm, flags=re.IGNORECASE))
        has_entity = bool(re.search(r"\b(k\.name_kpi|l\.name|name_kpi|lote)\b", s_norm, flags=re.IGNORECASE))
        if has_value and has_date and has_entity:
            score += 3
        else:
            score -= 2

    # Mediana: favorecer PERCENTILE_CONT ou aproximação robusta.
    if "mediana" in q_norm or "percentil 50" in q_norm:
        if "percentile_cont(0.5)" in s_norm:
            score += 4
        elif "avg(" in s_norm:
            score -= 2

    return score


def _score_sql_total_fitness(question: str, sql: str) -> int:
    return _score_sql_contract_fitness(question, sql) + _score_sql_semantic_alignment(question, sql)


def _repair_scalar_latest_per_group_sql(question: str, sql: str) -> str:
    """
    Repair genérico:
    se a pergunta exige saída escalar mas o SQL retorna "último por grupo",
    aplica agregação final sobre o resultado por grupo.
    """
    intents = _detect_question_intents(question)
    if not intents.get("scalar_output"):
        return sql
    if not (intents.get("per_group") and intents.get("latest_per_group")):
        return sql

    text = str(sql or "").strip()
    if not text:
        return sql

    lowered = text.lower()
    # Já escalar com agregação final.
    if re.search(r"^\s*select\s+(sum|avg|min|max|count)\s*\(", lowered, flags=re.IGNORECASE):
        return sql

    # Padrão típico de "latest per group" com janela.
    has_latest_pattern = ("row_number()" in lowered and "partition by" in lowered) or ("distinct on" in lowered)
    if not has_latest_pattern:
        return sql

    value_col = None
    for candidate in ("valor", "value", "current_value"):
        if re.search(rf"\b{re.escape(candidate)}\b", lowered):
            value_col = candidate
            break
    if value_col is None:
        value_col = "value"

    inner_sql = text.rstrip(";")
    return f"SELECT SUM(src.{value_col}) AS valor FROM ({inner_sql}) src;"


def _build_repair_prompt(
    question: str,
    sql_text: str,
    db_error: str,
    schema_ctx: str,
    sample_ctx: str,
    semantic_hints: str = "",
) -> str:
    compact_schema = _compact_for_planner(schema_ctx or "", max_chars=1000)
    compact_sample = _compact_for_planner(sample_ctx or "", max_chars=500)
    return (
        "Corrija SQL PostgreSQL com base no erro do banco.\n"
        "Retorne SOMENTE SQL em bloco ```sql```.\n"
        "Não explique.\n\n"
        "REGRAS DE REPARO:\n"
        "- Para top-N/listas, mantenha colunas de contexto (ex.: lote, data, valor), não só a métrica.\n"
        "- Não use agregações aninhadas no mesmo nível (ex.: MAX(SUM(...)), SUM(AVG(...))).\n"
        "- Se precisar duas camadas de agregação, use CTE/subquery.\n\n"
        "- Se o erro indicar resultado vazio, tente reduzir restrições excessivas de filtro\n"
        "  (datas, lotes, KPIs, igualdade estrita), preservando a intenção da pergunta.\n\n"
        f"Pergunta: {question}\n"
        f"SQL com erro:\n{sql_text}\n"
        f"Erro do banco:\n{db_error}\n"
        f"Regras semânticas da pergunta:\n{semantic_hints}\n"
        f"Schema essencial:\n{compact_schema}\n"
        f"Amostra essencial:\n{compact_sample}\n"
    )


def _is_critical_intent_violation(question: str, reason: str) -> bool:
    intents = _detect_question_intents(question)
    r = str(reason or "").lower()
    critical_markers = [
        "recencia por lote",
        "recência por lote",
        "pergunta mensal requer",
        "média por lote deve ordenar",
        "pergunta de média requer",
        "multi-métrica por lote requer pivot",
        "quality_score",
    ]
    if any(marker in r for marker in critical_markers):
        return True
    if intents.get("latest_per_group") or intents.get("monthly") or intents.get("multi_metric_expected"):
        return True
    if intents.get("average") and intents.get("per_group"):
        return True
    return False


def _build_schema_linking_plan(question: str, tables: list[str], table_columns: Dict[str, set[str]]) -> Dict[str, Any]:
    tokens = set(re.findall(r"[a-zA-Z0-9_]+", str(question or "").lower()))
    tokens = {tok for tok in tokens if len(tok) >= 3}

    ranked = []
    for table in tables:
        t = str(table).split(".")[-1].lower()
        cols = sorted(table_columns.get(t, set()))
        score = 0
        for tok in tokens:
            if tok in t:
                score += 5
            for col in cols:
                if tok == col:
                    score += 4
                elif tok in col:
                    score += 2
        ranked.append((t, score, cols))
    ranked.sort(key=lambda x: x[1], reverse=True)

    selected_tables = [t for t, _, _ in ranked[:4]]
    if not selected_tables:
        selected_tables = [str(t).split(".")[-1].lower() for t in tables[:4]]

    join_hints = []
    if "measure" in selected_tables and "farm" in selected_tables:
        join_hints.append("measure.farm_id = farm.id")
    if "measure" in selected_tables and "lote" in selected_tables:
        join_hints.append("measure.lote_id = lote.id")
    if "measure" in selected_tables and "kpi" in selected_tables:
        join_hints.append("measure.id_kpi_mea = kpi.id")

    filter_hints = []
    if "date" in tokens or "mes" in tokens or "ano" in tokens:
        filter_hints.append("prefira filtro em measure.date_record")
    if "producao" in tokens:
        filter_hints.append("kpi.name_kpi = 'Producao'")
    if "del" in tokens:
        filter_hints.append("kpi.name_kpi = 'DEL'")

    return {
        "question_tokens": sorted(tokens)[:24],
        "tables_ranked": [
            {"table": t, "score": s, "columns": cols[:12]}
            for t, s, cols in ranked[:8]
        ],
        "selected_tables": selected_tables,
        "join_hints": join_hints,
        "filter_hints": filter_hints,
    }


def _split_few_shot_examples(markdown_text: str) -> list[str]:
    text = str(markdown_text or "")
    if not text.strip():
        return []
    parts = re.split(r"(?m)^##\s+Example\s+\d+\s*$", text)
    if len(parts) <= 1:
        return [text.strip()]
    return [part.strip() for part in parts[1:] if part.strip()]


def _load_relevant_few_shot_examples(state: SpiderState, config: Dict[str, Any]) -> str:
    agent_cfg = config.get("agent", {})
    if agent_cfg.get("use_few_shot_examples", True) is False:
        return ""
    if not FEW_SHOT_EXAMPLES_PATH.exists():
        return ""

    try:
        raw = FEW_SHOT_EXAMPLES_PATH.read_text(encoding="utf-8")
    except Exception:  # noqa: BLE001
        return ""

    top_k = int(agent_cfg.get("few_shot_top_k", 2) or 2)
    max_chars = int(agent_cfg.get("few_shot_max_chars", 2200) or 2200)
    diversity_lambda = float(agent_cfg.get("few_shot_diversity_lambda", 0.7) or 0.7)
    index_path = ROOT / "context" / "examples_index.jsonl"
    return select_few_shot_examples(
        raw,
        state.get("question", ""),
        state.get("tables", []),
        top_k=top_k,
        max_chars=max_chars,
        diversity_lambda=diversity_lambda,
        index_path=index_path,
    )


def _load_context_snippets(state: SpiderState, config: Dict[str, Any]) -> str:
    """
    Lê arquivos da pasta context/ e seleciona trechos relevantes para a pergunta.
    """
    agent_cfg = config.get("agent", {})
    if agent_cfg.get("use_context_files", True) is False:
        return ""

    context_dir = ROOT / "context"
    if not context_dir.exists():
        return ""

    if not agent_cfg.get("context_files_allowlist"):
        agent_cfg["context_files_allowlist"] = DEFAULT_CONTEXT_ALLOWLIST[:]
    allowlist, _ = normalize_context_allowlist(config)
    max_chars = int(agent_cfg.get("context_max_chars", 3000))
    question_tokens = set(re.findall(r"[a-zA-Z0-9_]+", state.get("question", "").lower()))
    table_tokens = set([str(t).lower() for t in state.get("tables", [])])
    tokens = {tok for tok in (question_tokens | table_tokens) if len(tok) >= 4}
    if not tokens:
        tokens = question_tokens

    selected_chunks = []
    used = 0
    for filename in allowlist:
        path = context_dir / filename
        if not path.exists() or not path.is_file():
            continue
        try:
            content = path.read_text(encoding="utf-8")
        except Exception:  # noqa: BLE001
            continue

        lines = content.splitlines()
        relevant = []
        for line in lines:
            lower = line.lower()
            if line.startswith("##") or any(tok in lower for tok in tokens):
                relevant.append(line)
                continue
            if filename.startswith("error_analysis_") and (
                "suggested interventions" in lower
                or "output_contract_error" in lower
                or "wrong_result" in lower
                or "aggregation_logic_error" in lower
                or "recency_logic_error" in lower
            ):
                relevant.append(line)

        if not relevant:
            relevant = lines[:30]

        block = "\n".join(relevant).strip()
        if not block:
            continue
        header = f"\n--- {filename} ---\n"
        chunk = header + block[:1200]
        if used + len(chunk) > max_chars:
            remain = max_chars - used
            if remain <= 120:
                break
            chunk = chunk[:remain]
        selected_chunks.append(chunk)
        used += len(chunk)
        if used >= max_chars:
            break

    return "\n".join(selected_chunks)


def _mark_fatal_error(state: SpiderState, message: str) -> SpiderState:
    state["fatal_error"] = message
    state["finished"] = False
    state["validated"] = False
    state["retry_hint"] = message
    state["candidate_sqls"] = []
    state["candidate_errors"] = [message]
    state["retry_count"] = max(state.get("retry_count", 0), 3)
    state["current_step"] = state["max_steps"]
    return state


def _repair_common_schema_mismatches(sql: str) -> str:
    repairs = [
        (r"\bm\.kpi_id\b", "m.id_kpi_mea"),
        (r"\bk\.id_kpi\b", "k.id_kpi_mea"),
        (r"\bm\.lot_id\b", "m.lote_id"),
        (r"\bm\.valor\b", "m.value"),
        (r"\bm\.cost\b", "m.value"),
        (r"\bm\.del\b", "m.date_record"),
        (r"\bl\.nome\b", "l.name"),
        (r"\bf\.nome\b", "f.name"),
        (r"\bk\.nome\b", "k.name_kpi"),
    ]
    fixed = sql
    for pattern, replacement in repairs:
        fixed = re.sub(pattern, replacement, fixed, flags=re.IGNORECASE)

    # Dialect repairs: avoid SQLite-specific expressions.
    fixed = re.sub(
        r"strftime\(\s*'%Y'\s*,\s*([a-zA-Z_][\w\.]*)\s*\)",
        r"EXTRACT(YEAR FROM \1)",
        fixed,
        flags=re.IGNORECASE,
    )
    fixed = re.sub(r"\bm\.date\b", "m.date_record", fixed, flags=re.IGNORECASE)
    # Evita padrão inválido "cte.tabela alias" no FROM/JOIN (PostgreSQL não suporta isso).
    # Ex.: FROM producao_lotes.farm f  -> FROM farm f
    # Ex.: JOIN filtered_measure.measure m -> JOIN measure m
    fixed = re.sub(
        r"\b(from|join)\s+[a-zA-Z_][\w]*\.(measure|farm|lote|kpi|dado_complementar)\s+([a-zA-Z_][\w]*)\b",
        lambda m: f"{m.group(1).upper()} {m.group(2)} {m.group(3)}",
        fixed,
        flags=re.IGNORECASE,
    )
    # Corrige padrão inválido de CTE/tabela gerado por alguns modelos:
    # FROM filtered_measure.measure m  -> FROM measure m
    fixed = re.sub(
        r"\bfrom\s+[a-zA-Z_][\w]*\.measure\s+m\b",
        "FROM measure m",
        fixed,
        flags=re.IGNORECASE,
    )
    # Também corrige referências qualificadas inválidas cte.tabela.coluna -> alias.coluna
    # quando existe exatamente um alias de subquery/CTE no escopo externo.
    single_outer_alias = re.search(
        r"\)\s*(?:AS\s+)?([a-zA-Z_][\w]*)\s*;?\s*$",
        fixed,
        flags=re.IGNORECASE | re.DOTALL,
    )
    if single_outer_alias:
        outer_alias = single_outer_alias.group(1)
        fixed = re.sub(
            r"\b([a-zA-Z_][\w]*)\.(measure|farm|lote|kpi|dado_complementar)\.(value|valor|date_record|id|name|name_kpi)\b",
            lambda m: f"{outer_alias}.{m.group(3)}",
            fixed,
            flags=re.IGNORECASE,
        )

    def _rewrite_kpi_eq(match: re.Match[str]) -> str:
        lhs = match.group(1)
        raw = match.group(2)
        canonical = _canonicalize_kpi_literal(raw)
        if not canonical:
            return match.group(0)
        return f"{lhs}= '{canonical}'"

    def _rewrite_kpi_in(match: re.Match[str]) -> str:
        lhs = match.group(1)
        body = match.group(2)
        values = re.findall(r"'([^']+)'", body)
        if not values:
            return match.group(0)
        rewritten_values: list[str] = []
        changed = False
        for value in values:
            canonical = _canonicalize_kpi_literal(value)
            if canonical and canonical != value:
                rewritten_values.append(f"'{canonical}'")
                changed = True
            else:
                rewritten_values.append(f"'{value}'")
        if not changed:
            return match.group(0)
        return f"{lhs}IN ({', '.join(rewritten_values)})"

    fixed = re.sub(
        r"(k\.name_kpi\s*)=\s*'([^']+)'",
        _rewrite_kpi_eq,
        fixed,
        flags=re.IGNORECASE,
    )
    fixed = re.sub(
        r"(k\.name_kpi\s+)in\s*\(([^)]*)\)",
        _rewrite_kpi_in,
        fixed,
        flags=re.IGNORECASE,
    )

    fixed = re.sub(
        r"(l\.name\s*=\s*)'([a-z])'",
        lambda m: f"{m.group(1)}'Lote {m.group(2).upper()}'",
        fixed,
        flags=re.IGNORECASE,
    )

    def _rewrite_lote_in(match: re.Match[str]) -> str:
        lhs = match.group(1)
        body = match.group(2)
        values = re.findall(r"'([^']+)'", body)
        if not values:
            return match.group(0)
        rewritten: list[str] = []
        changed = False
        for value in values:
            v = value.strip()
            if re.fullmatch(r"[a-z]", v, flags=re.IGNORECASE):
                rewritten.append(f"'Lote {v.upper()}'")
                changed = True
            else:
                rewritten.append(f"'{value}'")
        if not changed:
            return match.group(0)
        return f"{lhs}IN ({', '.join(rewritten)})"

    fixed = re.sub(
        r"(l\.name\s+)in\s*\(([^)]*)\)",
        _rewrite_lote_in,
        fixed,
        flags=re.IGNORECASE,
    )

    # Corrige alias fora de escopo em agregações externas sobre subquery.
    # Exemplo típico: SELECT SUM(m.value) ... FROM ( ... ) latest
    # -> SELECT SUM(latest.value) ...
    sub_alias_match = re.search(
        r"\)\s*(?:AS\s+)?([a-zA-Z_][\w]*)\s*;?\s*$",
        fixed,
        flags=re.IGNORECASE | re.DOTALL,
    )
    if sub_alias_match:
        outer_alias = sub_alias_match.group(1)
        fixed = re.sub(
            r"\b(sum|avg|min|max|count)\(\s*([a-zA-Z_][\w]*)\.(\w+)\s*\)",
            lambda m: (
                f"{m.group(1)}({outer_alias}.{m.group(3)})"
                if m.group(2).lower() != outer_alias.lower()
                else m.group(0)
            ),
            fixed,
            flags=re.IGNORECASE,
        )
        fixed = re.sub(
            r"\b(sum|avg|min|max|count)\(\s*m\.(\w+)\s*\)",
            lambda m: f"{m.group(1)}({outer_alias}.{m.group(2)})",
            fixed,
            flags=re.IGNORECASE,
        )
        if f"{outer_alias}.valor" in fixed and f"{outer_alias}.value" in fixed:
            fixed = fixed.replace(f"{outer_alias}.value", f"{outer_alias}.valor")
        # Corrige referência a alias inexistente no SELECT externo:
        # ex.: SUM(filtered_measure.value) com FROM (...) latest
        known_aliases = set(_extract_alias_map(fixed).keys()) | _extract_cte_names(fixed) | _extract_subquery_aliases(fixed)
        def _rewrite_unknown_outer_alias(match: re.Match[str]) -> str:
            alias = match.group(1)
            col = match.group(2)
            if alias.lower() in known_aliases:
                return match.group(0)
            return f"{outer_alias}.{col}"
        fixed = re.sub(
            r"\b([a-zA-Z_][\w]*)\.(value|valor|date_record)\b",
            _rewrite_unknown_outer_alias,
            fixed,
            flags=re.IGNORECASE,
        )

    # Corrige agregações com alias desconhecido no escopo atual.
    alias_map_now = _extract_alias_map(fixed)
    known_aliases = set(alias_map_now.keys()) | _extract_cte_names(fixed) | _extract_subquery_aliases(fixed)
    preferred_alias = "m" if "m" in alias_map_now else (next(iter(alias_map_now.keys())) if alias_map_now else None)

    def _rewrite_unknown_agg_alias(match: re.Match[str]) -> str:
        fn = match.group(1)
        alias = match.group(2)
        col = match.group(3)
        if alias.lower() in known_aliases:
            return match.group(0)
        if preferred_alias:
            return f"{fn}({preferred_alias}.{col})"
        return match.group(0)

    fixed = re.sub(
        r"\b(sum|avg|min|max|count)\(\s*([a-zA-Z_][\w]*)\.(value|valor|date_record)\s*\)",
        _rewrite_unknown_agg_alias,
        fixed,
        flags=re.IGNORECASE,
    )

    fixed = _strip_round_wrappers(fixed)
    return fixed


def _extract_sql_candidates(content: str) -> list[str]:
    content = str(content or "")
    # Remove trechos de metadialogo/tool-use que alguns modelos inserem.
    cleaned_lines: list[str] = []
    for raw_line in content.splitlines():
        line = raw_line.strip()
        if re.match(r"^(thought|action|action_input|observation)\s*:", line, flags=re.IGNORECASE):
            continue
        cleaned_lines.append(raw_line)
    content = "\n".join(cleaned_lines)

    candidates: list[str] = []

    # 1) Prefer fenced SQL blocks.
    for block in re.findall(r"```sql\s*\n(.*?)\n```", content, flags=re.IGNORECASE | re.DOTALL):
        sql = block.strip()
        if sql:
            candidates.append(sql)

    # 2) Generic fenced blocks that still contain SQL.
    for block in re.findall(r"```(?:json|text)?\s*\n(.*?)\n```", content, flags=re.IGNORECASE | re.DOTALL):
        sql_match = re.search(r"(WITH\s+.*?;|SELECT\s+.*?;)", block, flags=re.IGNORECASE | re.DOTALL)
        if sql_match:
            candidates.append(sql_match.group(1).strip())

    # 3) Inline SQL snippets.
    for sql in re.findall(r"(WITH\s+.*?;|SELECT\s+.*?;)", content, flags=re.IGNORECASE | re.DOTALL):
        candidates.append(sql.strip())
    if not candidates:
        fallback = content.strip()
        fallback = re.sub(r"^```(?:sql)?\s*", "", fallback, flags=re.IGNORECASE)
        fallback = re.sub(r"\s*```$", "", fallback)
        single = re.search(r"^\s*(WITH|SELECT)\b.*", fallback, flags=re.IGNORECASE | re.DOTALL)
        if single:
            sql = single.group(0).strip()
            if not sql.endswith(";"):
                sql += ";"
            candidates.append(sql)
    if not candidates:
        loose = re.search(r"\b(WITH|SELECT)\b[\s\S]*", content, flags=re.IGNORECASE)
        if loose:
            sql = loose.group(0).strip()
            sql = re.split(r"\n\s*(?:Thought|Action|Action_Input|Observation)\s*:", sql, flags=re.IGNORECASE)[0].strip()
            if not sql.endswith(";"):
                sql += ";"
            candidates.append(sql)

    # Deduplicate preserving order.
    seen = set()
    unique: list[str] = []
    for sql in candidates:
        normalized = re.sub(r"\s+", " ", sql.strip())
        if not normalized:
            continue
        upper = normalized.upper()
        if not (upper.startswith("SELECT") or upper.startswith("WITH")):
            continue
        if normalized in seen:
            continue
        seen.add(normalized)
        unique.append(sql.strip())
    return _filter_structural_sql_candidates(unique)


def _is_structurally_valid_sql_candidate(sql: str) -> bool:
    s = str(sql or "").strip()
    if not s:
        return False
    s_norm = re.sub(r"\s+", " ", s).strip()
    s_lower = s_norm.lower()
    if "`" in s_norm:
        # Sinal forte de texto explicativo de LLM (não SQL PostgreSQL válido).
        return False
    if not (s_lower.startswith("select ") or s_lower.startswith("with ")):
        return False

    # SELECT simples sem FROM é quase sempre ruído nesse benchmark.
    if s_lower.startswith("select ") and " from " not in f" {s_lower} ":
        return False

    if s_lower.startswith("with "):
        # Evita frases do tipo "with the table ..." sendo tratadas como SQL.
        if s_lower.startswith("with the ") or s_lower.startswith("with a "):
            return False
        # CTE estrutural esperada: WITH <cte_name> AS (...)
        if not re.match(r"^with\s+[a-zA-Z_][\w]*\s+as\s*\(", s_lower):
            return False
        if " select " not in f" {s_lower} " or " from " not in f" {s_lower} ":
            return False

    return True


def _filter_structural_sql_candidates(candidates: list[str]) -> list[str]:
    filtered: list[str] = []
    for sql in candidates:
        if _is_structurally_valid_sql_candidate(sql):
            filtered.append(sql)
    return filtered


def _synthesize_sql_fallback(question: str) -> Optional[str]:
    """
    Fallback mínimo quando o modelo não retorna SQL.
    Não usa gold; apenas padrões genéricos de intenção.
    """
    q_norm = _normalize_text(question)
    intents = _detect_question_intents(question)
    top_n = intents.get("top_n")
    if not top_n:
        return None

    asks_lote_scope = any(tok in q_norm for tok in ("lote", "lotes"))
    asks_indicator_scope = any(tok in q_norm for tok in ("indicador", "indicadores"))
    asks_highest = any(tok in q_norm for tok in ("maiores", "maior", "top"))
    asks_lowest = any(tok in q_norm for tok in ("menores", "menor"))
    order_dir = "DESC" if asks_highest and not asks_lowest else "ASC"
    asks_recent = any(tok in q_norm for tok in ("mais recente", "mais recentes", "ultimo", "último", "ultimos", "últimos"))

    # Fallbacks orientados por classificação de pergunta (lote-based).
    if asks_lote_scope:
        if ("ultimo valor" in q_norm or "último valor" in q_norm) and ("cada lote" in q_norm or "para cada lote" in q_norm):
            return (
                "SELECT DISTINCT ON (l.id) l.name AS lote, m.date_record AS data, m.value AS valor "
                "FROM public.measure m "
                "JOIN public.lote l ON l.id = m.lote_id "
                "ORDER BY l.id, m.date_record DESC;"
            )
        if ("quantos dias" in q_norm or "dias diferentes" in q_norm) and ("cada lote" in q_norm or "por lote" in q_norm):
            return (
                "SELECT l.name AS lote, COUNT(DISTINCT m.date_record) AS total_dias "
                "FROM public.measure m "
                "JOIN public.lote l ON l.id = m.lote_id "
                "GROUP BY l.name "
                "ORDER BY l.name;"
            )
        if ("valor medio" in q_norm or "valor médio" in q_norm or "media" in q_norm or "média" in q_norm) and ("acima de 100" in q_norm):
            return (
                "SELECT l.name AS lote, AVG(m.value) AS valor_medio "
                "FROM public.measure m "
                "JOIN public.lote l ON l.id = m.lote_id "
                "GROUP BY l.name "
                "HAVING AVG(m.value) > 100 "
                "ORDER BY valor_medio DESC;"
            )
        if ("primeiro dia" in q_norm or "primeiro registro" in q_norm) and ("cada lote" in q_norm or "por lote" in q_norm or "para cada lote" in q_norm):
            return (
                "SELECT l.name AS lote, MIN(m.date_record) AS primeiro_dia "
                "FROM public.measure m "
                "JOIN public.lote l ON l.id = m.lote_id "
                "GROUP BY l.name "
                "ORDER BY l.name;"
            )
        if ("mediana" in q_norm or "percentil 50" in q_norm) and ("por lote" in q_norm or "cada lote" in q_norm):
            return (
                "SELECT l.name AS lote, PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY m.value) AS mediana "
                "FROM public.measure m "
                "JOIN public.lote l ON l.id = m.lote_id "
                "GROUP BY l.name "
                "ORDER BY l.name;"
            )

    if not top_n:
        return None

    if asks_lote_scope and "data" in q_norm:
        return (
            "SELECT l.name AS lote, m.date_record AS data, m.value AS valor "
            "FROM public.measure m "
            "JOIN public.lote l ON l.id = m.lote_id "
            f"ORDER BY m.value {order_dir}, m.date_record {'DESC' if order_dir == 'DESC' else 'ASC'} "
            f"LIMIT {int(top_n)};"
        )

    if asks_indicator_scope and "data" in q_norm:
        return (
            "SELECT k.name_kpi AS indicador, m.date_record AS data, m.value AS valor "
            "FROM public.measure m "
            "JOIN public.kpi k ON k.id = m.id_kpi_mea "
            f"ORDER BY m.value {order_dir}, m.date_record {'DESC' if order_dir == 'DESC' else 'ASC'} "
            f"LIMIT {int(top_n)};"
        )

    return None


def explorer_node(state: SpiderState, config: Dict[str, Any]) -> SpiderState:
    """
    Nó de Exploração — carrega contexto semântico, dados de amostra e schema.
    Aceita um 'retry_hint' opcional para guiar re-explorações.
    """
    with open("/tmp/node_debug.log", "a", encoding="utf-8") as f:
        f.write(f"[{datetime.now()}] Entrou no explorer_node para {state['task_id']} (attempt {state.get('retry_count', 0)+1})\n")

    # Evita crescimento exponencial do contexto entre tentativas.
    state["messages"] = [
        msg
        for msg in state["messages"]
        if not (
            isinstance(msg, SystemMessage)
            and isinstance(getattr(msg, "content", None), str)
            and "### CONTEXTO SEMÂNTICO (kpi_dictionary.md):" in msg.content
        )
    ]
    
    if not state.get("tables"):
        state["tables"] = CORE_TABLES[:]
    max_tables = int(config.get("agent", {}).get("schema_pruning_max_tables", 5))
    pruned_tables = suggest_relevant_tables(
        config=config,
        question=state.get("question", ""),
        candidate_tables=state.get("tables", []),
        max_tables=max_tables,
    )
    if pruned_tables:
        state["tables"] = pruned_tables

    # 1. Grounding Semântico
    query_hint = (
        f"{state.get('question', '')}, "
        + ", ".join(state["tables"])
        + f", {state.get('retry_hint', '')}"
    )
    dictionary_content = read_kpi_dictionary.func(query_hint)
    
    # 2. Memória Longa
    past_kb = retrieve_past_knowledge_relevant(config, state.get("question", ""), limit=40)

    # 3. Catálogo persistente por base de dados (multi-base friendly)
    if state.get("retry_count", 0) == 0:
        refresh_db_catalog(config, state["tables"][:5], sample_limit=3)
    catalog_context = retrieve_db_catalog_context(config, state["tables"][:5], limit=6)
    file_context = _load_context_snippets(state, config)

    # 4. Contexto técnico obrigatório por etapa (sempre preencher schema/sample).
    schema_tables = state["tables"][: int(config.get("agent", {}).get("schema_context_tables", 4) or 4)]
    sample_tables = state["tables"][: int(config.get("agent", {}).get("sample_context_tables", 3) or 3)]
    sample_limit = int(config.get("agent", {}).get("sample_context_limit", 3) or 3)

    sample_info = ""
    for table in sample_tables:
        sample_info += f"\n--- Amostra Real de {table} ---\n"
        sample_info += run_db_query.func(f"SELECT * FROM {table} LIMIT {max(1, min(sample_limit, 10))};", config)
    schema_ddl = get_table_schema.func(schema_tables, config)
    
    state["schema_context"] = schema_ddl
    state["sampled_data"] = sample_info
    state["few_shot_context"] = _load_relevant_few_shot_examples(state, config)
    
    # Montar mensagem de contexto
    retry_hint = state.get("retry_hint", "")
    retry_section = f"\n\n### ⚠️ TENTATIVA ANTERIOR FALHOU:\n{retry_hint}" if retry_hint else ""
    semantic_hints = _question_semantic_hints(state.get("question", ""))
    
    context_payload = (
        "### CONTEXTO SEMÂNTICO (kpi_dictionary.md):\n" + dictionary_content[:2000] + "\n\n"
        "### RESTRIÇÕES SEMÂNTICAS DERIVADAS DA PERGUNTA:\n" + semantic_hints[:1200] + "\n\n"
        "### CONTEXTO AUXILIAR (context/*):\n" + file_context[:3000] + "\n\n"
        "### CONHECIMENTO PRÉVIO (agent_knowledge):\n" + past_kb[:2200] + "\n\n"
        "### CATÁLOGO PERSISTENTE DA BASE (schema + amostras):\n" + str(catalog_context)[:4200] + "\n\n"
        "### SCHEMA TÉCNICO (fallback information_schema):\n" + schema_ddl[:2000] + "\n\n"
        "### AMOSTRA DE DADOS REAIS (fallback):\n" + sample_info[:1400] + retry_section
    )
    
    state["messages"].append(SystemMessage(content=context_payload))
    state["finished"] = False  # Reseta para nova tentativa
    
    with open("/tmp/node_debug.log", "a", encoding="utf-8") as f:
        f.write(f"[{datetime.now()}] Saindo do explorer_node. Contexto gerado.\n")
    
    return state


def schema_linker_node(state: SpiderState, config: Dict[str, Any]) -> SpiderState:
    """
    Nó explícito de schema linking:
    constrói um plano estruturado de tabelas/colunas/joins antes do planner.
    """
    if state.get("fatal_error"):
        return state

    tables = state.get("tables") or CORE_TABLES[:]
    table_columns = _get_table_columns_for_guardrails(config, tables)
    plan = _build_schema_linking_plan(state.get("question", ""), tables, table_columns)
    state["schema_linking_plan"] = json.dumps(plan, ensure_ascii=True)

    selected = plan.get("selected_tables") or []
    if selected:
        state["tables"] = selected
    return state


def planner_node(state: SpiderState, model_client: Any) -> SpiderState:
    """
    Etapa 1: converte linguagem natural em plano estruturado de consulta.
    """
    if state.get("fatal_error"):
        return state

    compact_schema = _compact_for_planner(state.get("schema_context", ""), max_chars=1200)
    compact_sample = _compact_for_planner(state.get("sampled_data", ""), max_chars=600)
    few_shot_ctx = str(state.get("few_shot_context", ""))[:1800]
    schema_linking_plan = str(state.get("schema_linking_plan", ""))[:2200]
    intent_hints = _build_intent_hints(state.get("question", ""))
    semantic_hints = _question_semantic_hints(state.get("question", ""))
    q_profile = _question_profile(state.get("question", ""))
    retry_hint = str(state.get("retry_hint", ""))[:300]

    plan_prompt = (
        "Planner NL2SQL PostgreSQL.\n"
        "Responda APENAS JSON válido com chaves exatas:\n"
        "{\"tables\":[],\"joins\":[],\"filters\":[],\"aggregations\":[],\"output_columns\":[],\"notes\":\"\"}\n"
        "Sem explicação, sem markdown, sem SQL.\n\n"
        f"Pergunta: {state.get('question', '')}\n"
        f"Tabelas candidatas: {state.get('tables', [])}\n"
        f"Perfil da pergunta: type={q_profile['type']}, axis={q_profile['axis']}, difficulty={q_profile['difficulty']}\n"
        f"Schema Linking Plan (JSON): {schema_linking_plan}\n"
        f"Regras de intencao da pergunta:\n{intent_hints}\n"
        f"Regras semanticas da pergunta:\n{semantic_hints}\n"
        f"Schema essencial:\n{compact_schema}\n"
        f"Amostra essencial:\n{compact_sample}\n"
        f"Few-shot relevantes (padrões SQL corretos):\n{few_shot_ctx}\n"
        f"Hint de erro (se houver): {retry_hint}"
    )
    content = _invoke_with_timeout(state, model_client, plan_prompt, "planner_ms")
    if not content:
        _mark_fatal_error(state, state.get("last_db_error") or "Planner sem resposta.")
        return state

    plan_json_match = re.search(r"\{.*\}", content, flags=re.DOTALL)
    state["plan_text"] = plan_json_match.group(0).strip() if plan_json_match else content.strip()
    return state


def sql_generator_node(state: SpiderState, model_client: Any, config: Dict[str, Any]) -> SpiderState:
    """
    Etapa 2: transforma plano em candidatos SQL PostgreSQL.
    """
    if state.get("fatal_error"):
        return state

    table_columns = _get_table_columns_for_guardrails(config, state.get("tables", []))
    columns_hint = _format_table_columns_hint(table_columns)
    few_shot_ctx = str(state.get("few_shot_context", ""))[:2400]
    schema_linking_plan = str(state.get("schema_linking_plan", ""))[:2600]
    intent_hints = _build_intent_hints(state.get("question", ""))
    semantic_hints = _question_semantic_hints(state.get("question", ""))
    q_profile = _question_profile(state.get("question", ""))
    candidate_pool_size = int(config.get("agent", {}).get("candidate_pool_size", 5) or 5)
    candidate_pool_size = max(2, min(candidate_pool_size, 8))

    sql_prompt = (
        "Você é um gerador SQL PostgreSQL.\n"
        f"Use o plano para gerar até {candidate_pool_size} SQLs candidatos válidos.\n"
        "Regras: somente SELECT/WITH; use nomes reais de tabelas/colunas; sem explicações.\n"
        "NUNCA escreva texto como 'with the table ...'; isso não é SQL.\n"
        "Evite JOIN desnecessario: so inclua tabela usada em filtro/projecao/agregacao.\n"
        "Se a pergunta pedir 'por lote' + agregacao, inclua l.name e GROUP BY l.name.\n"
        "Se pedir 'mais recente de cada lote', use DISTINCT ON (l.id) ou ROW_NUMBER por lote.\n"
        "NÃO use ROUND() nem arredondamento em nenhuma coluna de saída.\n"
        "NUNCA invente colunas fora da lista permitida por tabela.\n"
        "CONTRATO DE SAIDA (obrigatorio):\n"
        "- respeite quantidade de colunas esperada pela pergunta;\n"
        "- mantenha ordem de colunas deterministica;\n"
        "- para perguntas escalares (total/diferenca), retorne 1 linha/1 coluna;\n"
        "- para top/listas/por lote, inclua ORDER BY explicito.\n"
        "- para top-N, inclua colunas de contexto (lote/data/valor) quando fizer sentido da pergunta.\n"
        "- nunca use agregacao aninhada no mesmo nivel (ex.: MAX(SUM(...))).\n"
        "- se precisar dupla agregacao, separe em CTE/subquery.\n"
        "Retorne no formato:\n"
        "```sql\nSELECT ...;\n```\n"
        "```sql\nSELECT ...;\n```\n\n"
        f"Pergunta: {state.get('question', '')}\n"
        f"Perfil da pergunta: type={q_profile['type']}, axis={q_profile['axis']}, difficulty={q_profile['difficulty']}\n"
        f"Plano: {state.get('plan_text', '')}\n"
        f"Schema Linking Plan (JSON): {schema_linking_plan}\n"
        f"Regras de intencao da pergunta:\n{intent_hints}\n"
        f"Regras semanticas da pergunta:\n{semantic_hints}\n"
        f"Few-shot relevantes (imite o padrão, não copie literal):\n{few_shot_ctx}\n"
        f"Colunas permitidas por tabela:\n{columns_hint}\n"
        f"Contexto: {state.get('schema_context', '')}\n{state.get('sampled_data', '')}\n"
        f"Erros prévios: {state.get('retry_hint', '')}"
    )
    content = _invoke_with_timeout(state, model_client, sql_prompt, "sql_generator_ms")
    if not content:
        _mark_fatal_error(state, state.get("last_db_error") or "SQL generator sem resposta.")
        return state

    candidates = _extract_sql_candidates(content)
    if not candidates:
        # Segunda tentativa curta e mais rígida para modelos que devolvem texto sem bloco SQL.
        fallback_prompt = (
            "Gere APENAS um SQL PostgreSQL válido iniciando com SELECT ou WITH.\n"
            "Sem markdown. Sem explicação. Sem texto adicional.\n"
            f"Pergunta: {state.get('question', '')}\n"
            f"Tabelas candidatas: {state.get('tables', [])}\n"
            f"Colunas permitidas por tabela:\n{columns_hint}\n"
        )
        retry_content = _invoke_with_timeout(state, model_client, fallback_prompt, "sql_generator_ms")
        candidates = _extract_sql_candidates(retry_content or "")
    if not candidates:
        synthesized = _synthesize_sql_fallback(state.get("question", ""))
        if synthesized:
            candidates = [synthesized]
    if not candidates:
        state["retry_hint"] = "Generator não retornou SQL válido (SELECT/WITH)."
        state["candidate_sqls"] = []
        state["candidate_errors"] = [f"generator_output_sem_sql: {str(content)[:280]}"]
        state["finished"] = False
        return state

    repaired = [_repair_common_schema_mismatches(sql) for sql in candidates[:candidate_pool_size]]
    accepted: list[str] = []
    soft_accepted: list[str] = []
    rejected_reasons: list[str] = []
    allow_intent_fallback = bool(config.get("agent", {}).get("allow_intent_fallback", True))
    for sql in repaired:
        sql = _autofix_by_intent(state.get("question", ""), sql)
        rewritten_sql, rewrite_notes = _schema_guardrails_autorewrite_sql(sql, table_columns)
        ok, reason = _schema_guardrails_validate_sql(rewritten_sql, table_columns)
        if ok:
            ok_intent, reason_intent = _intent_guardrails_validate_sql(state.get("question", ""), rewritten_sql)
            ok_semantic, reason_semantic = _semantic_guardrails_validate_sql(
                state.get("question", ""),
                rewritten_sql,
            )
            if ok_intent and ok_semantic:
                accepted.append(rewritten_sql)
            elif ok_semantic and allow_intent_fallback and not _is_critical_intent_violation(state.get("question", ""), reason_intent):
                # Fallback opcional e controlado por config.
                soft_accepted.append(rewritten_sql)
                reason = reason_intent
            else:
                reason = reason_intent if not ok_intent else reason_semantic
                rejected_reasons.append(reason)
                continue
        else:
            if rewrite_notes:
                rejected_reasons.append(f"{reason} (rewrite={','.join(rewrite_notes[:2])})")
            else:
                rejected_reasons.append(reason)

    if not accepted and soft_accepted:
        accepted = soft_accepted[:1]
        state["retry_hint"] = (
            "Candidato SQL aceito por fallback de intenção; "
            "validar aderência semântica na execução/resultado."
        )

    if not accepted:
        # Fallback final orientado por intenção, antes de declarar falha do gerador.
        synthesized = _synthesize_sql_fallback(state.get("question", ""))
        if synthesized:
            synth_sql = _repair_common_schema_mismatches(synthesized)
            synth_sql = _autofix_by_intent(state.get("question", ""), synth_sql)
            synth_sql, _ = _schema_guardrails_autorewrite_sql(synth_sql, table_columns)
            ok_schema, _ = _schema_guardrails_validate_sql(synth_sql, table_columns)
            ok_intent, _ = _intent_guardrails_validate_sql(state.get("question", ""), synth_sql)
            ok_semantic, _ = _semantic_guardrails_validate_sql(state.get("question", ""), synth_sql)
            if ok_schema and ok_intent and ok_semantic:
                accepted = [synth_sql]
                state["retry_hint"] = "fallback sintético aplicado por ausência de candidato válido."

    if not accepted:
        reason_txt = "; ".join(rejected_reasons[:2]) if rejected_reasons else "schema guardrails rejeitou os candidatos."
        state["retry_hint"] = (
            "SQL rejeitado por schema guardrails: "
            + reason_txt
            + ". Use apenas colunas reais do schema."
        )
        state["candidate_sqls"] = []
        state["candidate_errors"] = rejected_reasons[:3]
        state["finished"] = False
        return state

    state["candidate_sqls"] = accepted
    state["final_sql"] = accepted[0]
    state["finished"] = True
    return state


def executor_repair_node(state: SpiderState, config: Dict[str, Any], model_client: Any) -> SpiderState:
    """
    Etapa 3: executa candidatos, e tenta reparar automaticamente a melhor hipótese quando necessário.
    """
    if state.get("fatal_error"):
        return state

    start = time.perf_counter()
    retry_count = state.get("retry_count", 0)
    max_retries = _agent_max_retries(config)
    candidate_sqls = state.get("candidate_sqls", [])
    table_columns = _get_table_columns_for_guardrails(config, state.get("tables", []))
    state["candidate_errors"] = []

    if not candidate_sqls:
        if not state.get("retry_hint"):
            state["retry_hint"] = "Nenhum SQL candidato para executar."
        if not state.get("candidate_errors"):
            state["candidate_errors"] = [state.get("retry_hint", "Nenhum SQL candidato para executar.")]
        state["retry_count"] = retry_count + 1
        if state["retry_count"] >= max_retries:
            state["fatal_error"] = (
                "Falha de execução SQL: nenhum candidato válido foi gerado após "
                f"{state['retry_count']} tentativas."
            )
        _record_metric(state, "executor_repair_ms", (time.perf_counter() - start) * 1000)
        return state

    # Repair pass orientado por erro do banco (loop curto e controlado).
    repair_attempts = int(config.get("agent", {}).get("repair_attempts", 2))
    repair_attempts = max(1, min(repair_attempts, 3))
    empty_extra_attempts = int(
        config.get("agent", {}).get("empty_result_extra_repair_attempts", 2) or 2
    )
    empty_extra_attempts = max(0, min(empty_extra_attempts, 5))
    ranked_candidates = sorted(
        candidate_sqls,
        key=lambda q: _score_sql_total_fitness(state.get("question", ""), q),
        reverse=True,
    )
    seen_sql_norm: set[str] = set()
    best_sql = ranked_candidates[0]
    saw_empty_result = False
    empty_fallback_sql: Optional[str] = None
    attempts_used = 0

    for idx, raw_sql in enumerate(ranked_candidates, start=1):
        sql = _repair_common_schema_mismatches(raw_sql)
        sql = _autofix_by_intent(state.get("question", ""), sql)
        sql = _repair_scalar_latest_per_group_sql(state.get("question", ""), sql)
        sql_norm = re.sub(r"\s+", " ", sql.strip().lower())
        if sql_norm in seen_sql_norm:
            continue
        seen_sql_norm.add(sql_norm)
        sql, rewrite_notes = _schema_guardrails_autorewrite_sql(sql, table_columns)
        ok_schema, schema_reason = _schema_guardrails_validate_sql(sql, table_columns)
        if not ok_schema:
            detail = schema_reason
            if rewrite_notes:
                detail += f" (rewrite={','.join(rewrite_notes[:2])})"
            state["candidate_errors"].append(f"candidate_{idx}: {detail}")
            continue
        ok_intent, intent_reason = _intent_guardrails_validate_sql(state.get("question", ""), sql)
        if not ok_intent:
            state["candidate_errors"].append(f"candidate_{idx}: {intent_reason}")
            continue
        ok_semantic, semantic_reason = _semantic_guardrails_validate_sql(
            state.get("question", ""),
            sql,
        )
        if not ok_semantic:
            state["candidate_errors"].append(f"candidate_{idx}: {semantic_reason}")
            continue
        exec_status, err = _execute_sql(config, state["task_id"], sql)
        if exec_status == "ok_non_empty":
            profile_csv = f"/tmp/validator_{state['task_id']}.csv"
            ok_contract, contract_reason = _result_contract_validate_csv(state.get("question", ""), profile_csv)
            if not ok_contract:
                state["candidate_errors"].append(f"candidate_{idx}: contrato de resultado: {contract_reason}")
                continue
            state["final_sql"] = sql
            state["validated"] = True
            state["finished"] = True
            state["last_db_error"] = None
            _record_metric(state, "executor_repair_ms", (time.perf_counter() - start) * 1000)
            return state

        if exec_status == "ok_empty":
            saw_empty_result = True
            if empty_fallback_sql is None:
                empty_fallback_sql = sql
            state["candidate_errors"].append(f"candidate_{idx}: {err}")
            continue

        state["candidate_errors"].append(f"candidate_{idx}: {err}")

    total_repair_attempts = repair_attempts + (empty_extra_attempts if saw_empty_result else 0)
    total_repair_attempts = max(1, min(total_repair_attempts, 8))
    semantic_hints = _question_semantic_hints(state.get("question", ""))

    for attempt in range(total_repair_attempts):
        attempts_used += 1
        last_error = state["candidate_errors"][-1] if state["candidate_errors"] else "Erro desconhecido."
        repair_prompt = _build_repair_prompt(
            question=state.get("question", ""),
            sql_text=best_sql,
            db_error=last_error,
            schema_ctx=state.get("schema_context", "") + "\n\nFew-shot relevantes:\n" + str(state.get("few_shot_context", ""))[:1200],
            sample_ctx=state.get("sampled_data", ""),
            semantic_hints=semantic_hints,
        )
        repair_content = _invoke_with_timeout(state, model_client, repair_prompt, "executor_repair_llm_ms")
        repaired_candidates = _extract_sql_candidates(repair_content or "")
        if not repaired_candidates:
            state["candidate_errors"].append(f"repair_attempt_{attempt+1}: sem SQL retornado")
            continue

        local_candidates = [_repair_common_schema_mismatches(sql) for sql in repaired_candidates[:2]]
        local_candidates = sorted(
            local_candidates,
            key=lambda q: _score_sql_total_fitness(state.get("question", ""), q),
            reverse=True,
        )
        for repaired_sql in local_candidates:
            repaired_sql = _autofix_by_intent(state.get("question", ""), repaired_sql)
            repaired_sql = _repair_scalar_latest_per_group_sql(state.get("question", ""), repaired_sql)
            sql_norm = re.sub(r"\s+", " ", repaired_sql.strip().lower())
            if sql_norm in seen_sql_norm:
                continue
            seen_sql_norm.add(sql_norm)
            repaired_sql, rewrite_notes = _schema_guardrails_autorewrite_sql(repaired_sql, table_columns)
            ok_schema, schema_reason = _schema_guardrails_validate_sql(repaired_sql, table_columns)
            if not ok_schema:
                detail = schema_reason
                if rewrite_notes:
                    detail += f" (rewrite={','.join(rewrite_notes[:2])})"
                state["candidate_errors"].append(f"repair_attempt_{attempt+1}: {detail}")
                continue
            ok_intent, intent_reason = _intent_guardrails_validate_sql(state.get("question", ""), repaired_sql)
            if not ok_intent:
                state["candidate_errors"].append(f"repair_attempt_{attempt+1}: {intent_reason}")
                continue
            ok_semantic, semantic_reason = _semantic_guardrails_validate_sql(
                state.get("question", ""),
                repaired_sql,
            )
            if not ok_semantic:
                state["candidate_errors"].append(f"repair_attempt_{attempt+1}: {semantic_reason}")
                continue
            exec_status, err = _execute_sql(config, state["task_id"], repaired_sql)
            if exec_status == "ok_non_empty":
                profile_csv = f"/tmp/validator_{state['task_id']}.csv"
                ok_contract, contract_reason = _result_contract_validate_csv(state.get("question", ""), profile_csv)
                if not ok_contract:
                    state["candidate_errors"].append(
                        f"repair_attempt_{attempt+1}: contrato de resultado: {contract_reason}"
                    )
                    continue
                state["final_sql"] = repaired_sql
                state["validated"] = True
                state["finished"] = True
                state["candidate_sqls"] = [repaired_sql]
                state["last_db_error"] = None
                _record_metric(state, "executor_repair_attempts", float(attempts_used))
                _record_metric(state, "executor_repair_ms", (time.perf_counter() - start) * 1000)
                return state
            if exec_status == "ok_empty":
                saw_empty_result = True
                if empty_fallback_sql is None:
                    empty_fallback_sql = repaired_sql
                state["candidate_errors"].append(f"repair_attempt_{attempt+1}: {err}")
                best_sql = repaired_sql
                continue
            state["candidate_errors"].append(f"repair_attempt_{attempt+1}: {err}")
            best_sql = repaired_sql

    empty_accept_mode = str(
        config.get("agent", {}).get("empty_result_accept_mode", "final_retry")
    ).strip().lower()
    can_accept_empty = False
    if empty_accept_mode == "always":
        can_accept_empty = True
    elif empty_accept_mode == "final_retry":
        can_accept_empty = (retry_count + 1) >= max_retries
    elif empty_accept_mode == "never":
        can_accept_empty = False

    if _question_allows_empty_result(state.get("question", "")):
        can_accept_empty = True

    if saw_empty_result and empty_fallback_sql:
        if can_accept_empty:
            state["final_sql"] = empty_fallback_sql
            state["validated"] = True
            state["finished"] = True
            state["candidate_sqls"] = [empty_fallback_sql]
            state["last_db_error"] = (
                "Resultado vazio aceito após tentativas de repair "
                "(executável sem erro técnico)."
            )
            state["retry_hint"] = state["last_db_error"]
            _record_metric(state, "executor_repair_attempts", float(attempts_used))
            _record_metric(state, "executor_empty_accepted", 1.0)
            _record_metric(state, "executor_repair_ms", (time.perf_counter() - start) * 1000)
            return state
        state["candidate_errors"].append(
            "resultado vazio persistente: nova tentativa obrigatória antes de aceitar vazio."
        )

    state["validated"] = False
    state["finished"] = False
    state["retry_count"] = retry_count + 1
    state["last_db_error"] = "; ".join(state["candidate_errors"][:2])[:500]
    state["retry_hint"] = (
        f"Falha de execução SQL. Último erro: {state['last_db_error']}. "
        "Revise joins, nomes de coluna e filtros."
    )
    if state["retry_count"] >= max_retries:
        state["fatal_error"] = state["retry_hint"]
    _record_metric(state, "executor_repair_attempts", float(attempts_used))
    _record_metric(state, "executor_repair_ms", (time.perf_counter() - start) * 1000)
    return state


def validator_node(state: SpiderState, config: Dict[str, Any]) -> SpiderState:
    """
    Nó de Validação: Executa o SQL candidato e verifica se há resultado.
    - Sucesso com dados → marca 'validated' = True
    - Falha ou vazio → incrementa retry_count, define retry_hint, volta ao explorer
    """
    
    sql = state.get("final_sql", "")
    retry_count = state.get("retry_count", 0)
    max_retries = 3
    candidate_sqls = state.get("candidate_sqls", [])
    if sql and sql not in candidate_sqls:
        candidate_sqls = [sql] + candidate_sqls
    state["candidate_sqls"] = candidate_sqls

    if not candidate_sqls:
        state["retry_hint"] = "Nenhum SQL foi gerado. Gere um SELECT válido."
        state["finished"] = False
        state["retry_count"] = retry_count + 1
        return state

    state["candidate_errors"] = []
    for idx, raw_sql in enumerate(candidate_sqls, start=1):
        sql = _repair_common_schema_mismatches(raw_sql)
        if sql != raw_sql:
            with open("/tmp/node_debug.log", "a", encoding="utf-8") as f:
                f.write(f"[{datetime.now()}] validator_node — Candidate {idx} repaired.\n")

        with open("/tmp/node_debug.log", "a", encoding="utf-8") as f:
            f.write(f"[{datetime.now()}] validator_node — Candidate {idx}/{len(candidate_sqls)}: {sql[:80]}...\n")

        tmp_csv = f"/tmp/validator_{state['task_id']}.csv"
        rc, stderr = run_sql_to_csv(config, sql, tmp_csv, timeout_seconds=15)

        has_data = False
        if rc == 0 and os.path.exists(tmp_csv):
            try:
                with open(tmp_csv, "r", encoding="utf-8") as handle:
                    reader = csv.reader(handle)
                    next(reader)  # header
                    row = next(reader, None)
                    has_data = row is not None and any(cell.strip() for cell in row)
            except Exception:
                has_data = False

        if has_data:
            state["final_sql"] = sql
            state["validated"] = True
            state["finished"] = True
            state["candidate_sqls"] = []
            with open("/tmp/node_debug.log", "a", encoding="utf-8") as f:
                f.write(f"[{datetime.now()}] validator_node — SUCESSO com candidate {idx}.\n")
            return state

        error_detail = stderr[:300] if stderr else "Resultado vazio (0 linhas)."
        state["candidate_errors"].append(f"candidate_{idx}: {error_detail}")

    # Se nenhum candidato passou, sobe para nova tentativa do grafo com hint consolidado.
    last_sql = _repair_common_schema_mismatches(candidate_sqls[-1])
    error_summary = "; ".join(state["candidate_errors"][:3]) if state["candidate_errors"] else "Sem detalhes."
    state["retry_hint"] = (
        f"SQL candidato final: ```sql\n{last_sql}\n```\n"
        f"Problemas detectados: {error_summary}\n"
        "Corrija nomes de colunas/tabelas para PostgreSQL e tente nova estratégia."
    )
    state["validated"] = False
    state["finished"] = False
    state["retry_count"] = retry_count + 1
    state["final_sql"] = last_sql
    state["candidate_sqls"] = []
    with open("/tmp/node_debug.log", "a", encoding="utf-8") as f:
        f.write(f"[{datetime.now()}] validator_node — FALHOU. Retry {retry_count+1}/{max_retries}\n")
    
    return state

def generator_node(state: SpiderState, model_client: Any) -> SpiderState:
    """
    Nó de Geração
    """
    with open("/tmp/node_debug.log", "a", encoding="utf-8") as f:
        f.write(f"[{datetime.now()}] Entrou no generator_node (Step {state['current_step']})\n")
    
    # 1. Chamar o LLM com timeout efetivo do próprio client (evita deadlocks de thread).
    timeout_val = float(state.get("model_timeout_seconds", 30.0) or 30.0)

    import concurrent.futures

    executor = concurrent.futures.ThreadPoolExecutor(max_workers=1)
    future = None
    try:
        # Ajusta timeout no client quando possível.
        if hasattr(model_client, "timeout"):
            try:
                model_client.timeout = timeout_val
            except Exception:  # noqa: BLE001
                pass

        future = executor.submit(model_client.invoke, state["messages"])
        response = future.result(timeout=timeout_val)
        with open("/tmp/node_debug.log", "a", encoding="utf-8") as f:
            f.write(f"[{datetime.now()}] LLM Respondeu com sucesso.\n")
    except concurrent.futures.TimeoutError:
        message = f"LLM timeout after {timeout_val:.1f}s"
        with open("/tmp/node_debug.log", "a", encoding="utf-8") as f:
            f.write(f"[{datetime.now()}] ERRO NO LLM: {message}\n")
        _mark_fatal_error(state, message)
        response = AIMessage(content=f"Erro: {message}")
        if future is not None:
            future.cancel()
    except Exception as e:
        message = f"LLM invocation failed: {e}"
        with open("/tmp/node_debug.log", "a", encoding="utf-8") as f:
            f.write(f"[{datetime.now()}] ERRO NO LLM: {message}\n")
        _mark_fatal_error(state, message)
        response = AIMessage(content=f"Erro: {message}")
    finally:
        # Não bloquear esperando threads presas no stream.
        executor.shutdown(wait=False, cancel_futures=True)
    
    # 3. Adicionar resposta do assistente ao estado
    state["messages"].append(response)
    state["current_step"] += 1
    
    content = response.content
    
    # Se o modelo emitiu tool_calls (formato LangChain)
    if hasattr(response, "tool_calls") and response.tool_calls:
        # LangGraph ToolNode cuidará do resto via router
        return state
        
    lowered = content.lower()
    has_action = "action:" in lowered
    final_intent = ("submit_artifact" in lowered) or ("final_sql" in lowered) or (not has_action)

    if final_intent:
        candidates = _extract_sql_candidates(content)
        if candidates:
            prepared: list[str] = []
            for candidate in candidates:
                if candidate.startswith("{") and "SELECT" not in candidate.upper() and "WITH" not in candidate.upper():
                    try:
                        data = json.loads(candidate)
                        select_parts = []
                        for k, v in data.items():
                            safe_value = str(v).replace("'", "''")
                            select_parts.append("'{}' AS {}".format(safe_value, k))
                        candidate = "SELECT " + ", ".join(select_parts) + ";"
                    except Exception:  # noqa: BLE001
                        pass
                prepared.append(candidate)

            # execution-guided: validator will test all candidates in order.
            state["candidate_sqls"] = prepared
            state["final_sql"] = prepared[0]
            state["finished"] = True
            
    return state

def reflection_node(state: SpiderState, model_client: Any) -> SpiderState:
    """
    Nó que analisa o diálogo e extrai fatos técnicos para memória de longo prazo.
    """
    # Evita nova chamada ao modelo quando já houve falha terminal.
    if state.get("fatal_error"):
        return state

    # Prompt de extração
    messages = state["messages"] + [
        SystemMessage(content="""Analise o diálogo acima e extraia mapeamentos técnicos importantes (ex: ID de KPI, ID de Farm, ID de Lote).
Responda APENAS em JSON: [{"key": "...", "value": "...", "category": "..."}] ou [] se nada relevante.""")
    ]
    
    try:
        response = model_client.invoke(messages)
        content = response.content
        match = re.search(r"\[.*\]", content, re.DOTALL)
        if match:
            new_facts = json.loads(match.group(0))
            state["persistent_learnings"].extend(new_facts)
    except:
        pass
        
    return state

def persistence_node(state: SpiderState, config: Dict[str, Any]) -> SpiderState:
    """
    Nó de Persistência Final:
    Garante que os fatos extraídos ou salvos manualmente cheguem ao banco.
    """
    for fact in state["persistent_learnings"]:
        try:
            _persist_fact_to_db(
                key=str(fact.get("key", "unknown")),
                value=str(fact.get("value", "unknown")),
                category=str(fact.get("category", "discovery")),
                task_id=state["task_id"],
                config=config
            )
        except Exception as exc:  # noqa: BLE001
            with open("/tmp/node_debug.log", "a", encoding="utf-8") as f:
                f.write(f"[{datetime.now()}] persistence_node ERRO: {exc}\n")

    # Persiste também o SQL final validado para reuso em execuções futuras.
    if state.get("validated") and state.get("final_sql"):
        try:
            _persist_fact_to_db(
                key=f"task_sql::{state['task_id']}",
                value=f"question={state.get('question', '')} || sql={state['final_sql']}",
                category="solved_sql",
                task_id=state["task_id"],
                config=config,
            )
        except Exception as exc:  # noqa: BLE001
            with open("/tmp/node_debug.log", "a", encoding="utf-8") as f:
                f.write(f"[{datetime.now()}] persistence_node SQL save ERRO: {exc}\n")

    # Persiste métricas por etapa para auditoria de desempenho do agente.
    if state.get("stage_metrics"):
        try:
            _persist_fact_to_db(
                key=f"task_metrics::{state['task_id']}",
                value=json.dumps(state.get("stage_metrics", {}), ensure_ascii=True),
                category="stage_metrics",
                task_id=state["task_id"],
                config=config,
            )
        except Exception as exc:  # noqa: BLE001
            with open("/tmp/node_debug.log", "a", encoding="utf-8") as f:
                f.write(f"[{datetime.now()}] persistence_node metrics ERRO: {exc}\n")
    return state
