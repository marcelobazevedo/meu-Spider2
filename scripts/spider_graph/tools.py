import os
import sys
import json
import re
import hashlib
import csv
import io
from pathlib import Path
from typing import List, Dict, Any
from langchain_core.tools import tool

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from eval_utils import run_sql_to_csv

def _escape_sql(value: str) -> str:
    return str(value).replace("'", "''")


def _db_identity(config: Dict[str, Any]) -> Dict[str, str]:
    db = config.get("database", {})
    host = str(db.get("host", "localhost"))
    port = str(db.get("port", "5432"))
    dbname = str(db.get("dbname", "postgres"))
    schema = str(db.get("schema", "public"))
    source = f"{host}:{port}/{dbname}:{schema}"
    fingerprint = hashlib.sha1(source.encode("utf-8")).hexdigest()[:16]
    return {
        "host": host,
        "port": port,
        "dbname": dbname,
        "schema": schema,
        "source": source,
        "fingerprint": fingerprint,
    }


def _normalize_identifier(name: str) -> str:
    clean = str(name).split(".")[-1].strip().lower()
    if not re.fullmatch(r"[a-z_][a-z0-9_]*", clean):
        return ""
    return clean


def _ensure_agent_knowledge_table(config: Dict[str, Any]) -> None:
    ddl = """
    ALTER TABLE IF EXISTS public.agent_knowledge
    ADD COLUMN IF NOT EXISTS db_fingerprint text;

    ALTER TABLE IF EXISTS public.agent_knowledge
    ADD COLUMN IF NOT EXISTS db_name text;

    ALTER TABLE IF EXISTS public.agent_knowledge
    ADD COLUMN IF NOT EXISTS schema_name text;

    ALTER TABLE IF EXISTS public.agent_knowledge
    ADD COLUMN IF NOT EXISTS source_id text;

    ALTER TABLE IF EXISTS public.agent_knowledge
    ALTER COLUMN schema_name SET DEFAULT 'public';

    CREATE TABLE IF NOT EXISTS public.agent_knowledge (
        id serial PRIMARY KEY,
        task_id text,
        db_fingerprint text NOT NULL,
        db_name text,
        schema_name text NOT NULL DEFAULT 'public',
        source_id text,
        key text,
        value text,
        category text,
        created_at timestamp DEFAULT now()
    );

    DO $$
    BEGIN
        IF EXISTS (
            SELECT 1
            FROM information_schema.table_constraints
            WHERE table_schema = 'public'
              AND table_name = 'agent_knowledge'
              AND constraint_name = 'agent_knowledge_key_key'
        ) THEN
            ALTER TABLE public.agent_knowledge DROP CONSTRAINT agent_knowledge_key_key;
        END IF;
    END $$;

    DROP INDEX IF EXISTS public.agent_knowledge_key_key;
    CREATE UNIQUE INDEX IF NOT EXISTS agent_knowledge_db_key_unique
        ON public.agent_knowledge (db_fingerprint, key);

    CREATE INDEX IF NOT EXISTS agent_knowledge_db_category_idx
        ON public.agent_knowledge (db_fingerprint, category, created_at DESC);

    CREATE TABLE IF NOT EXISTS public.agent_db_catalog (
        id serial PRIMARY KEY,
        db_fingerprint text NOT NULL,
        db_name text,
        schema_name text NOT NULL DEFAULT 'public',
        source_id text,
        table_name text NOT NULL,
        schema_csv text NOT NULL,
        sample_csv text,
        updated_at timestamptz NOT NULL DEFAULT now(),
        UNIQUE (db_fingerprint, schema_name, table_name)
    );

    CREATE INDEX IF NOT EXISTS agent_db_catalog_lookup_idx
        ON public.agent_db_catalog (db_fingerprint, schema_name, updated_at DESC);
    """
    run_sql_to_csv(config, ddl, "/tmp/agent_knowledge_bootstrap.csv", timeout_seconds=10)


def _sql_to_csv_string(config: Dict[str, Any], sql: str, timeout_seconds: int = 10) -> str:
    tmp_file = "/tmp/agent_knowledge_query.csv"
    rc, stderr = run_sql_to_csv(config, sql, tmp_file, timeout_seconds=timeout_seconds)
    if rc != 0:
        return f"Execution Error: {stderr}"
    try:
        with open(tmp_file, "r", encoding="utf-8") as handle:
            return handle.read()
    except Exception as exc:  # noqa: BLE001
        return f"Error reading results: {exc}"


def _tokenize_query(query: str) -> List[str]:
    tokens = re.findall(r"[a-zA-Z0-9_]+", (query or "").lower())
    stopwords = {"para", "com", "que", "de", "da", "do", "das", "dos", "mais", "menos", "mostre", "liste"}
    return [tok for tok in tokens if len(tok) >= 4 and tok not in stopwords][:8]


def _jaccard_similarity(a: List[str], b: List[str]) -> float:
    sa = set(a)
    sb = set(b)
    if not sa or not sb:
        return 0.0
    inter = len(sa & sb)
    union = len(sa | sb)
    if union == 0:
        return 0.0
    return inter / union


def _score_table_relevance(table_name: str, columns: List[str], tokens: List[str]) -> int:
    if not tokens:
        return 0
    score = 0
    table_lower = table_name.lower()
    cols_lower = [c.lower() for c in columns]
    for tok in tokens:
        if tok in table_lower:
            score += 5
        for col in cols_lower:
            if tok == col:
                score += 4
            elif tok in col:
                score += 2
    return score


@tool
def read_kpi_dictionary(query: str = "") -> str:
    """
    Consulta o dicionário de KPIs para entender o significado semântico das colunas.
    Diferente de um simples schema, aqui estão as regras de negócio.
    """
    path = Path(ROOT) / "context" / "kpi_dictionary.md"
    if not path.exists():
        return "Erro: kpi_dictionary.md não encontrado."
    
    content = path.read_text(encoding="utf-8")
    if not query:
        return content
        
    lines = content.split("\n")
    terms = [term.strip().lower() for term in re.split(r"[,\s]+", query) if term.strip()]
    if not terms:
        return content

    # Filtro por múltiplos termos; mantém headers de seção para contexto.
    relevant = [
        line
        for line in lines
        if line.startswith("##") or any(term in line.lower() for term in terms)
    ]
    if not relevant:
        return content
    return "\n".join(relevant)

@tool
def run_db_query(sql: str, config: Dict[str, Any]) -> str:
    """
    Executa consultas SQL para exploração (sampling) ou extração de dados finais.
    Retorna o resultado em formato CSV (string).
    """
    tmp_file = "/tmp/agent_graph_query.csv"
    # Adicionando LIMIT reflexivo se for uma query de exploração e o agente esqueceu
    # Evitar injetar em queries que já tem LIMIT ou que não são SELECT
    sql_clean = sql.strip().rstrip(";")
    if "select" in sql_clean.lower() and "limit" not in sql_clean.lower():
        sql_clean += " LIMIT 20"
    sql_clean += ";"
    
    code, stderr = run_sql_to_csv(config, sql_clean, tmp_file, timeout_seconds=15)
    if code != 0:
        return f"Execution Error: {stderr}"
    
    try:
        with open(tmp_file, "r", encoding="utf-8") as f:
            lines = f.readlines()
            if len(lines) > 50:
                return "".join(lines[:50]) + "... (truncated)"
            return "".join(lines)
    except Exception as e:
        return f"Error reading results: {e}"

@tool
def get_table_schema(tables: List[str], config: Dict[str, Any]) -> str:
    """
    Retorna informações técnicas das colunas no information_schema.
    """
    results = []
    for table in tables:
        table_clean = table.split(".")[-1]
        sql = f"""
        SELECT column_name, data_type, is_nullable
        FROM information_schema.columns 
        WHERE table_name = '{table_clean}' 
        AND table_schema = 'public'
        ORDER BY ordinal_position;
        """
        results.append(f"--- Schema for {table} ---")
        results.append(run_db_query.func(sql, config))
    return "\n".join(results)

def _persist_fact_to_db(key: str, value: str, category: str, task_id: str, config: Dict[str, Any]) -> str:
    """Helper interno para salvar no banco e no log."""
    _ensure_agent_knowledge_table(config)
    identity = _db_identity(config)

    safe_key = str(key).strip()[:200]
    safe_value = str(value).strip()[:2000]
    safe_category = str(category).strip()[:100]
    safe_task_id = str(task_id).strip()[:100]

    sql = f"""
    INSERT INTO public.agent_knowledge (
        task_id, db_fingerprint, db_name, schema_name, source_id, key, value, category
    )
    VALUES (
        '{_escape_sql(safe_task_id)}',
        '{_escape_sql(identity["fingerprint"])}',
        '{_escape_sql(identity["dbname"])}',
        '{_escape_sql(identity["schema"])}',
        '{_escape_sql(identity["source"])}',
        '{_escape_sql(safe_key)}',
        '{_escape_sql(safe_value)}',
        '{_escape_sql(safe_category)}'
    )
    ON CONFLICT (db_fingerprint, key)
    DO UPDATE SET
        value = EXCLUDED.value,
        category = EXCLUDED.category,
        task_id = EXCLUDED.task_id,
        db_name = EXCLUDED.db_name,
        schema_name = EXCLUDED.schema_name,
        source_id = EXCLUDED.source_id,
        created_at = now();
    """
    code, stderr = run_sql_to_csv(config, sql, "/tmp/save_k.csv", timeout_seconds=5)
    
    log_path = Path(ROOT) / "docs" / "agent_learnings.md"
    entry = f"- **[{safe_category}]** {safe_key}: {safe_value} (Task: {safe_task_id})\n"
    with open(log_path, "a", encoding="utf-8") as f:
        f.write(entry)
        
    if code == 0:
        return f"Sucesso: Fato '{key}' persistido."
    return f"Erro: {stderr}"


def log_cache_hit_event(config: Dict[str, Any], task_id: str, question: str, cached_sql: str) -> str:
    """
    Registra uso de cache no agent_knowledge para auditoria e aprendizado observável.
    """
    question_clean = str(question or "").strip()[:600]
    sql_clean = str(cached_sql or "").strip()[:1600]
    payload = f"question={question_clean} || sql={sql_clean}"
    return _persist_fact_to_db(
        key=f"cache_hit::{task_id}",
        value=payload,
        category="cache_hit",
        task_id=task_id,
        config=config,
    )


@tool
def save_fact(key: str, value: str, category: str = "discovery") -> str:
    """
    Persiste um fato aprendido (ex: mapeamento de ID, regra de negócio).
    Exemplo: Action_Input: {"key": "Producao", "value": "120", "category": "KPI"}
    """
    return f"Sucesso: Fato '{key}' registrado para persistência final."

@tool
def retrieve_past_knowledge(config: Dict[str, Any]) -> str:
    """
    Busca todos os fatos aprendidos anteriormente na tabela agent_knowledge.
    """
    _ensure_agent_knowledge_table(config)
    identity = _db_identity(config)
    sql = (
        "SELECT key, value, category, task_id "
        "FROM public.agent_knowledge "
        f"WHERE db_fingerprint = '{_escape_sql(identity['fingerprint'])}' "
        "ORDER BY created_at DESC "
        "LIMIT 40"
    )
    return _sql_to_csv_string(config, sql, timeout_seconds=10)


def retrieve_past_knowledge_relevant(config: Dict[str, Any], query: str, limit: int = 40) -> str:
    """
    Retorna subconjunto de conhecimentos com filtro simples por termos da pergunta.
    Fallback: últimos registros se não houver termos relevantes.
    """
    _ensure_agent_knowledge_table(config)
    identity = _db_identity(config)
    tokens = _tokenize_query(query)
    safe_limit = max(10, min(int(limit), 200))

    if not tokens:
        sql = (
            "SELECT key, value, category, task_id "
            "FROM public.agent_knowledge "
            f"WHERE db_fingerprint = '{_escape_sql(identity['fingerprint'])}' "
            "ORDER BY created_at DESC "
            f"LIMIT {safe_limit}"
        )
        return _sql_to_csv_string(config, sql, timeout_seconds=10)

    conditions = []
    for tok in tokens:
        escaped = tok.replace("'", "''")
        conditions.append(
            "(LOWER(key) LIKE '%{0}%' OR LOWER(value) LIKE '%{0}%' OR LOWER(category) LIKE '%{0}%')".format(escaped)
        )
    where_clause = " OR ".join(conditions)
    sql = (
        "SELECT key, value, category, task_id "
        "FROM public.agent_knowledge "
        f"WHERE db_fingerprint = '{_escape_sql(identity['fingerprint'])}' "
        f"  AND ({where_clause}) "
        "ORDER BY created_at DESC "
        f"LIMIT {safe_limit}"
    )
    return _sql_to_csv_string(config, sql, timeout_seconds=10)


def refresh_db_catalog(config: Dict[str, Any], tables: List[str], sample_limit: int = 3) -> None:
    """
    Atualiza cache persistente do schema/amostra para a base atual.
    """
    _ensure_agent_knowledge_table(config)
    identity = _db_identity(config)
    schema_name = identity["schema"]
    safe_limit = max(1, min(int(sample_limit), 10))

    for table in tables:
        table_clean = _normalize_identifier(table)
        if not table_clean:
            continue

        schema_sql = f"""
        SELECT column_name, data_type, is_nullable
        FROM information_schema.columns
        WHERE table_schema = '{_escape_sql(schema_name)}'
          AND table_name = '{_escape_sql(table_clean)}'
        ORDER BY ordinal_position;
        """
        schema_csv = _sql_to_csv_string(config, schema_sql, timeout_seconds=10)
        if schema_csv.startswith("Execution Error"):
            continue

        sample_sql = (
            f"SELECT * FROM {table_clean} LIMIT {safe_limit};"
        )
        sample_csv = _sql_to_csv_string(config, sample_sql, timeout_seconds=10)

        upsert_sql = f"""
        INSERT INTO public.agent_db_catalog (
            db_fingerprint, db_name, schema_name, source_id, table_name, schema_csv, sample_csv, updated_at
        )
        VALUES (
            '{_escape_sql(identity["fingerprint"])}',
            '{_escape_sql(identity["dbname"])}',
            '{_escape_sql(schema_name)}',
            '{_escape_sql(identity["source"])}',
            '{_escape_sql(table_clean)}',
            '{_escape_sql(schema_csv[:12000])}',
            '{_escape_sql(sample_csv[:8000])}',
            now()
        )
        ON CONFLICT (db_fingerprint, schema_name, table_name)
        DO UPDATE SET
            schema_csv = EXCLUDED.schema_csv,
            sample_csv = EXCLUDED.sample_csv,
            updated_at = now();
        """
        run_sql_to_csv(config, upsert_sql, "/tmp/agent_catalog_upsert.csv", timeout_seconds=10)


def retrieve_db_catalog_context(config: Dict[str, Any], tables: List[str], limit: int = 6) -> str:
    """
    Recupera contexto persistente da arquitetura e amostras para a base atual.
    """
    _ensure_agent_knowledge_table(config)
    identity = _db_identity(config)
    schema_name = identity["schema"]
    safe_limit = max(1, min(int(limit), 12))

    cleaned = [_normalize_identifier(t) for t in tables if str(t).strip()]
    cleaned = [t for t in cleaned if t]
    if cleaned:
        quoted = ", ".join("'{}'".format(_escape_sql(t)) for t in cleaned[:20])
        sql = f"""
        SELECT table_name, schema_csv, sample_csv
        FROM public.agent_db_catalog
        WHERE db_fingerprint = '{_escape_sql(identity["fingerprint"])}'
          AND schema_name = '{_escape_sql(schema_name)}'
          AND table_name IN ({quoted})
        ORDER BY updated_at DESC
        LIMIT {safe_limit};
        """
    else:
        sql = f"""
        SELECT table_name, schema_csv, sample_csv
        FROM public.agent_db_catalog
        WHERE db_fingerprint = '{_escape_sql(identity["fingerprint"])}'
          AND schema_name = '{_escape_sql(schema_name)}'
        ORDER BY updated_at DESC
        LIMIT {safe_limit};
        """
    return _sql_to_csv_string(config, sql, timeout_seconds=10)


def suggest_relevant_tables(
    config: Dict[str, Any],
    question: str,
    candidate_tables: List[str],
    max_tables: int = 5,
) -> List[str]:
    """
    Faz schema pruning simples: ranqueia tabelas por sobreposição semântica
    entre tokens da pergunta e nomes de tabela/coluna no information_schema.
    """
    cleaned = []
    for table in candidate_tables:
        norm = _normalize_identifier(table)
        if norm and norm not in cleaned:
            cleaned.append(norm)
    if not cleaned:
        return []

    tokens = _tokenize_query(question)
    if not tokens:
        return cleaned[:max_tables]

    schema_name = _db_identity(config)["schema"]
    quoted = ", ".join("'{}'".format(_escape_sql(t)) for t in cleaned[:30])
    sql = f"""
    SELECT table_name, column_name
    FROM information_schema.columns
    WHERE table_schema = '{_escape_sql(schema_name)}'
      AND table_name IN ({quoted})
    ORDER BY table_name, ordinal_position;
    """
    csv_content = _sql_to_csv_string(config, sql, timeout_seconds=10)
    if csv_content.startswith("Execution Error"):
        return cleaned[:max_tables]

    per_table: Dict[str, List[str]] = {t: [] for t in cleaned}
    lines = [ln.strip() for ln in csv_content.splitlines() if ln.strip()]
    for row in lines[1:]:
        parts = row.split(",", 1)
        if len(parts) != 2:
            continue
        tname = _normalize_identifier(parts[0])
        cname = parts[1].strip().strip('"').lower()
        if tname in per_table and cname:
            per_table[tname].append(cname)

    scored = []
    for table in cleaned:
        score = _score_table_relevance(table, per_table.get(table, []), tokens)
        scored.append((table, score))

    scored.sort(key=lambda item: item[1], reverse=True)
    top = [table for table, _ in scored[:max_tables] if table]
    return top or cleaned[:max_tables]


def retrieve_cached_sql_for_question(
    config: Dict[str, Any],
    question: str,
    min_similarity: float = 0.55,
    limit: int = 200,
) -> str:
    """
    Retorna SQL validado previamente (category=solved_sql) para pergunta similar
    dentro do mesmo db_fingerprint. Retorna string vazia se não houver match.
    """
    _ensure_agent_knowledge_table(config)
    identity = _db_identity(config)
    safe_limit = max(20, min(int(limit), 500))
    sql = f"""
    SELECT key, value, category, task_id
    FROM public.agent_knowledge
    WHERE db_fingerprint = '{_escape_sql(identity['fingerprint'])}'
      AND category = 'solved_sql'
    ORDER BY created_at DESC
    LIMIT {safe_limit};
    """
    csv_content = _sql_to_csv_string(config, sql, timeout_seconds=10)
    if csv_content.startswith("Execution Error"):
        return ""

    tokens_q = _tokenize_query(question or "")
    if not tokens_q:
        return ""

    best_sql = ""
    best_score = 0.0
    try:
        reader = csv.DictReader(io.StringIO(csv_content))
        for row in reader:
            raw_value = str(row.get("value", "") or "")
            # formato persistido: question=... || sql=...
            match = re.search(r"question=(.*?)\s*\|\|\s*sql=(.*)$", raw_value, flags=re.DOTALL)
            if not match:
                continue
            cached_question = match.group(1).strip()
            cached_sql = match.group(2).strip()
            if not cached_sql:
                continue
            upper = cached_sql.upper()
            if not (upper.startswith("SELECT") or upper.startswith("WITH")):
                continue
            score = _jaccard_similarity(tokens_q, _tokenize_query(cached_question))
            if score > best_score:
                best_score = score
                best_sql = cached_sql
    except Exception:  # noqa: BLE001
        return ""

    if best_score >= float(min_similarity):
        return best_sql
    return ""
