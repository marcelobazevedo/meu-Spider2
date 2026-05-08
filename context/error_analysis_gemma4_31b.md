# Error Analysis: `gemma4:31b`

Generated automatically on 2026-04-29T22:17:03.398142+00:00.

# Error Analysis Template

Use this file as the generic baseline for all models.

## Generic failure taxonomy

- schema_grounding_error: invented/mismatched tables or columns
- output_contract_error: wrong shape/order/alias in final result
- aggregation_logic_error: wrong aggregation level (detail vs final scalar)
- recency_logic_error: latest-by-group vs latest-global mismatch
- ordering_determinism_error: missing or unstable ORDER BY
- date_bucket_error: timestamp/date mismatch in monthly buckets
- execution_error: SQL fails in PostgreSQL

## Generic intervention checklist

1. Reinforce schema grounding (real table/column names only)
2. Enforce output contract (columns, order, aliases, cardinality)
3. Add execution-guided repair loops
4. Add deterministic ordering for list outputs
5. Add few-shot patterns for top-N, latest-by-group, scalar differences
6. Track per-task failures to drive targeted prompt updates


## Auto Taxonomy (2026-04-29 22:28:24Z)
- mode: `zero-shot`
- total_tasks: `20`
- total_error_tasks: `9`
- execution_accuracy_pct: `55.0`

### Category Counts
- `wrong_result`: `9`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_006: ex=0 without execution error
  - pg_008: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (9): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-29 22:40:53Z)
- mode: `few-shot`
- total_tasks: `20`
- total_error_tasks: `11`
- execution_accuracy_pct: `45.0`

### Category Counts
- `wrong_result`: `11`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_004: ex=0 without execution error
  - pg_008: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (11): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Runtime Event
- [2026-04-29 23:21:23Z] mode=`agent` task=`pg_012` success=`False` category=`execution_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: psql:<stdin>:11: ERROR:  missing FROM-clause entry for table "m"
LINE 1: SELECT SUM(m.value) AS total
                   ^; candidate_2: psql:<stdin>:11: ERROR:  missing FROM-clause entry for`

## Auto Taxonomy (2026-04-29 23:43:32Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `6`
- execution_accuracy_pct: `70.0`

### Category Counts
- `wrong_result`: `5`
- `missing_prediction`: `1`

### Task Examples
- `wrong_result`:
  - pg_007: ex=0 without execution error
  - pg_008: ex=0 without execution error
  - pg_014: ex=0 without execution error
- `missing_prediction`:
  - pg_012: missing prediction artifact

### Suggested Interventions
- `wrong_result` (5): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (1): Garantir isolamento por output-dir para evitar mistura de artefatos.
