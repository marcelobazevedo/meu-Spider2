# Prompt Contract For SQL Generation

Use this contract when prompting a model for this benchmark.

## Required instructions

- Use PostgreSQL syntax only.
- Return only SQL.
- Use only real tables and columns from the provided schema.
- Do not invent intermediate relations.
- Do not pluralize names if the exact plural does not exist.
- When the question is about KPI measurements, use `measure`, `farm`, `lote`, and `kpi`.
- When the question is about complementary monthly attributes, use `dado_complementar`.
- When the question explicitly mentions consolidated monthly view, use `v_lote_kpi_monthly`.
- When the question mentions quality/backfill metadata, use `v_measure_enriched` or `measure_event_history`.
- Prefer exact `k.name_kpi` matches over semantic paraphrases.
- Respect output shape exactly as requested by the question/gold style.

## Strong negative instructions

- Do not use table names such as `lotes`, `kpis`, `indicadores`, `registros`, `producao`, `consumo`, or `dados_complementares`.
- Do not use column names such as `date`, `valor`, or `lote` unless they truly exist in the schema.
- Do not assume a cleaned semantic layer exists.
- Do not output fallback SQL such as `SELECT * FROM kpi LIMIT 5`, `SELECT * FROM measure LIMIT 5`, or any generic exploratory query.
- Do not return extra columns when the question asks for one aggregate metric.
- Do not change column order in `SELECT` when the expected output is fixed.
- Do not skip `ORDER BY` if ranking/recency/output order is part of the request.

## Output contract checklist (critical for EX)

Before finalizing SQL, validate:

1. Projection has exact number of columns expected.
2. Column order is intentional and stable.
3. Aliases match the requested business names.
4. If question asks for a final scalar (total/difference), return one row/one metric.
5. If question asks "mais recente por grupo", use `DISTINCT ON (...) ... ORDER BY ... DESC` or equivalent deterministic logic.
6. For monthly buckets used as dates, prefer `DATE_TRUNC(... )::date`.
7. Keep deterministic ordering for list outputs (for example `ORDER BY ... DESC` for top-N, explicit ordering by key for grouped lists).
8. For question pattern "média ... por lote", output must be exactly: `lote` + aggregate metric (no extra raw columns).
9. For question pattern "qual lote teve a maior média ...", output must be exactly 1 row (`LIMIT 1`) with `lote` + aggregate metric.
10. For question pattern "valor mais recente por lote" with a final total, first compute latest row per lote (`DISTINCT ON (l.id)`), then aggregate in outer SELECT.
11. For question pattern "médias de dois KPIs por lote" (ex.: fat/pro), use conditional aggregation with one row por lote:
    - `AVG(CASE WHEN k.name_kpi = '<kpi1>' THEN m.value END)`
    - `AVG(CASE WHEN k.name_kpi = '<kpi2>' THEN m.value END)`
12. If question says "pela view mensal", prefer `v_lote_kpi_monthly`.
13. If question says "pela view enriquecida" or asks `quality_score`, prefer `v_measure_enriched`.
14. For view-based questions, keep projection minimal and aligned to question intent (avoid extra columns not requested).
15. For question pattern "média ... por lote" without explicit ordering by name, order by aggregate metric DESC.
16. For pattern "utilizando valor mais recente por lote, mostre o total ...", final output must be a single scalar column from an outer `SUM(...)` over latest-per-lote subquery.
17. If question explicitly starts with "Pela view mensal", generated SQL must read from `v_lote_kpi_monthly`.
18. For question pattern "liste os N maiores valores ...", return contextual rows (`lote`, `data`, `valor`) ordered by `valor DESC` and apply `LIMIT N`.
19. For question pattern "média de quality_score ... por lote", aggregate over `v_measure_enriched.quality_score` (never `measure.value`).
20. For top-N requests ("top 3", "3 maiores", "três maiores"), always include explicit limiter in final query (`LIMIT N` or `FETCH FIRST N ROWS ONLY`).
21. If using ranking window for top-N (`ROW_NUMBER/RANK`), final query must filter rank to `<= N` (do not return full ranked list).

## Minimal context package

The prompt should include:

1. real table list
2. real columns by table
3. KPI dictionary
4. 2 to 5 grounded examples

Without this package, `qwen2.5-coder:14b` tends to drift in output shape even when SQL is syntactically valid.
