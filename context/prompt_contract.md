# Prompt Contract For SQL Generation

Use this contract when prompting a model for this benchmark.

## Critical policy (highest priority)

- Generated SQL must use only base tables from the real schema.
- Views are forbidden in generated SQL, even if `gold_sql` uses views for offline evaluation.
- Allowed tables in generation: `public.measure`, `public.farm`, `public.lote`, `public.kpi`, `public.dado_complementar`, `public.measure_event_history`.

## Required instructions

- Use PostgreSQL syntax only.
- Return only SQL.
- Use only real tables and columns from the provided schema.
- Do not invent intermediate relations.
- Do not pluralize names if the exact plural does not exist.
- For generation, use base tables only; do not use views.
- When the question is about KPI measurements, use `measure`, `farm`, `lote`, and `kpi`.
- When the question is about complementary indicators/history, use `dado_complementar`.
- When the question mentions quality/backfill metadata, use `measure_event_history` joined to `measure`.
- Prefer exact `k.name_kpi` matches over semantic paraphrases.
- Respect output shape exactly as requested by the question/gold style.
- In `ORDER BY`, always use a qualified column (`m.date_record`, `m.value`, etc.) or a real alias from the current `SELECT`.
- For ranking/top-N, use deterministic tie-breakers (for example `ORDER BY m.value DESC, m.date_record DESC`).
- Use backfill fields only from `measure_event_history.payload`, never from `measure m`.
- If question mentions `nota de qualidade`, derive it from `measure_event_history.payload->>'quality_score'`.
- If question mentions `recomposição de histórico` or `backfill`, derive it from `measure_event_history.payload->>'is_backfill'`.
- If question mentions `indicador complementar`, use `dado_complementar` as the primary source.

## Strong negative instructions

- Do not use table names such as `lotes`, `kpis`, `indicadores`, `registros`, `producao`, `consumo`, or `dados_complementares`.
- Do not use column names such as `date`, `valor`, or `lote` unless they truly exist in the schema.
- Do not assume a cleaned semantic layer exists.
- Do not use views in generated SQL (`v_...`, `v_syn_...`).
- Do not reference table aliases that are not present in the same SELECT scope.
- Do not reference `m.*` in outer SELECT if `m` exists only inside a CTE/subquery.
- Do not join `dado_complementar` to `kpi` by `dc.atributo = k.id` or any integer/text id mix.
- Do not compute `nota de qualidade` as `AVG(m.value)` or from any `measure.value` aggregation.
- Do not answer complementary-indicator questions using `measure` as primary table.
- Do not output generic fallback queries (`SELECT * FROM lote`, `SELECT * FROM measure`) for analytical questions.
- Do not return extra columns when the question asks for one aggregate metric.
- Do not change column order in `SELECT` when the expected output is fixed.
- Do not skip `ORDER BY` if ranking/recency/output order is part of the request.
- Do not use unqualified `data_record` in `ORDER BY` when table aliases are present.
- Do not use `m.is_backfill` or `m.flag_recomposicao_historico` (these are not columns of `public.measure`).
- Do not use semantic aliases as KPI values (for example `Volume Produzido`, `Ingestão`, `Faturamento com leite`, `Venda do litro`) when exact `k.name_kpi` exists.
- Do not generate fallback SQL such as `SELECT * FROM measure LIMIT 5` or any query unrelated to the question intent.

## Output contract checklist (critical for EX)

Before finalizing SQL, validate:

1. Projection has exact number of columns expected.
2. Column order is intentional and stable.
3. Aliases match the requested business names.
4. If question asks for a final scalar (total/difference), return one row/one metric.
5. If question asks "mais recente por grupo", use `DISTINCT ON (...) ... ORDER BY ... DESC` or equivalent deterministic logic.
6. For monthly buckets used as dates, prefer `DATE_TRUNC(... )::date`.
7. Keep deterministic ordering for list outputs (for example `ORDER BY ... DESC` for top-N, explicit ordering by key for grouped lists).
8. For quality/backfill, derive fields from `measure_event_history.payload` (`quality_score`, `is_backfill`).
9. For complementary indicators, use `dado_complementar.atributo`, `data_ref`, `value` (never `measure`).
10. If question asks "mais recente por indicador complementar", partition by `atributo` (not by lote/KPI).
11. In outer SELECT after CTE, use only aliases/columns projected by the CTE (never hidden inner aliases).
12. If using subquery/CTE for ranking, ensure ORDER BY references projected columns from that scope.
13. For quality ranking (menor/maior nota de qualidade), project `lote`, `data`, `valor`, `nota_qualidade` and order by `nota_qualidade`.
14. For `recomposição de histórico por lote`, output should be grouped by lote with `COUNT(*)`.
15. For backfill queries, avoid alias leakage across scopes:
    - if a flag is computed in inner query/CTE, expose it as a plain column name (e.g. `is_backfill`);
    - in outer query, filter only by projected CTE columns (e.g. `x.is_backfill`), never by hidden inner aliases.
16. For `média da nota de qualidade ... por lote`, output should be exactly 2 columns: `lote`, `media_qualidade`.
17. For `compare ... nota de qualidade entre produção e DEL`, output should be exactly 2 columns: `indicador`, `media_qualidade`.
18. For `registro mais recente ... por lote ... nota de qualidade`, output should be exactly 4 columns: `lote`, `dia/data`, `valor`, `nota_qualidade`.
19. For complementary-indicator questions, never use `lote` as grouping key unless the question explicitly asks per lote.
20. If query references KPI measurements, ensure join path includes `measure -> kpi` and filter by exact `k.name_kpi`.
21. If query references farm, ensure farm filter uses real farm name present in question context (avoid accidental replacement).
22. If asking scalar metric (`AVG/SUM/COUNT/MAX/MIN`), avoid returning extra contextual columns.

## Minimal context package

The prompt should include:

1. real table list
2. real columns by table
3. KPI dictionary
4. 2 to 5 grounded examples

Without this package, `qwen2.5-coder:14b` tends to drift in output shape even when SQL is syntactically valid.
