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

## Strong negative instructions

- Do not use table names such as `lotes`, `kpis`, `indicadores`, `registros`, `producao`, `consumo`, or `dados_complementares`.
- Do not use column names such as `date`, `valor`, or `lote` unless they truly exist in the schema.
- Do not assume a cleaned semantic layer exists.

## Minimal context package

The prompt should include:

1. real table list
2. real columns by table
3. KPI dictionary
4. 2 to 5 grounded examples

Without this package, `ministral-3:14b` tends to hallucinate semantic relation names.
