# Error Analysis: `qwen2.5-coder:14b`

Generated automatically on 2026-04-24T02:49:31.300490+00:00.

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


## Auto Taxonomy (2026-04-24 02:50:13Z)
- mode: `zero-shot`
- total_tasks: `20`
- total_error_tasks: `20`
- execution_accuracy_pct: `0.0`

### Category Counts
- `schema_grounding_error`: `19`
- `sql_syntax_error`: `1`

### Task Examples
- `schema_grounding_error`:
  - pg_001: psql:<stdin>:3: ERROR:  relation "farm_production" does not exist
LINE 2: FROM farm_production
             ^
  - pg_002: psql:<stdin>:3: ERROR:  relation "farm_production" does not exist
LINE 2: FROM farm_production
             ^
  - pg_003: psql:<stdin>:3: ERROR:  relation "farm_data" does not exist
LINE 2: FROM farm_data
             ^
- `sql_syntax_error`:
  - pg_014: psql:<stdin>:4: ERROR:  syntax error at or near "3"
LINE 1: SELECT TOP 3 Total_Feed_Cost
                   ^

### Suggested Interventions
- `schema_grounding_error` (19): Aumentar grounding de schema e mapeamentos KPI; reforcar colunas permitidas.
- `sql_syntax_error` (1): Adicionar lint/rewrite defensivo para sintaxe PostgreSQL antes da execucao.

## Auto Taxonomy (2026-04-24 02:51:12Z)
- mode: `few-shot`
- total_tasks: `20`
- total_error_tasks: `8`
- execution_accuracy_pct: `60.0`

### Category Counts
- `wrong_result`: `8`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (8): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-24 02:55:45Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `4`
- execution_accuracy_pct: `80.0`

### Category Counts
- `wrong_result`: `4`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_009: ex=0 without execution error
  - pg_012: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (4): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-24 02:57:08Z)
- mode: `zero-shot`
- total_tasks: `20`
- total_error_tasks: `20`
- execution_accuracy_pct: `0.0`

### Category Counts
- `schema_grounding_error`: `19`
- `sql_syntax_error`: `1`

### Task Examples
- `schema_grounding_error`:
  - pg_001: psql:<stdin>:3: ERROR:  relation "farm_production" does not exist
LINE 2: FROM farm_production
             ^
  - pg_002: psql:<stdin>:3: ERROR:  relation "farm_production" does not exist
LINE 2: FROM farm_production
             ^
  - pg_003: psql:<stdin>:3: ERROR:  relation "farm_data" does not exist
LINE 2: FROM farm_data
             ^
- `sql_syntax_error`:
  - pg_014: psql:<stdin>:4: ERROR:  syntax error at or near "3"
LINE 1: SELECT TOP 3 Total_Feed_Cost
                   ^

### Suggested Interventions
- `schema_grounding_error` (19): Aumentar grounding de schema e mapeamentos KPI; reforcar colunas permitidas.
- `sql_syntax_error` (1): Adicionar lint/rewrite defensivo para sintaxe PostgreSQL antes da execucao.

## Auto Taxonomy (2026-04-24 02:58:07Z)
- mode: `few-shot`
- total_tasks: `20`
- total_error_tasks: `8`
- execution_accuracy_pct: `60.0`

### Category Counts
- `wrong_result`: `8`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (8): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-24 03:02:21Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `3`
- execution_accuracy_pct: `85.0`

### Category Counts
- `wrong_result`: `3`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_009: ex=0 without execution error
  - pg_012: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (3): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-25 15:16:30Z)
- mode: `zero-shot`
- total_tasks: `20`
- total_error_tasks: `18`
- execution_accuracy_pct: `10.0`

### Category Counts
- `wrong_result`: `15`
- `schema_grounding_error`: `2`
- `execution_error`: `1`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error
- `schema_grounding_error`:
  - pg_004: psql:<stdin>:14: ERROR:  column l.farm_id does not exist
LINE 10:     farm f ON l.farm_id = f.id
                       ^
HINT:  Perhaps you meant to reference the column "m.farm_id".
  - pg_015: psql:<stdin>:19: ERROR:  column l.farm_id does not exist
LINE 10:         farm f ON l.farm_id = f.id
                           ^
HINT:  Perhaps you meant to reference the column "m.farm_id".
- `execution_error`:
  - pg_012: psql:<stdin>:10: ERROR:  missing FROM-clause entry for table "m"
LINE 1: SELECT SUM(m.value) AS total_vaca_mastite
                   ^

### Suggested Interventions
- `wrong_result` (15): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `schema_grounding_error` (2): Aumentar grounding de schema e mapeamentos KPI; reforcar colunas permitidas.
- `execution_error` (1): Investigar categoria e adicionar regra/few-shot especifico.

## Auto Taxonomy (2026-04-25 15:17:28Z)
- mode: `few-shot`
- total_tasks: `20`
- total_error_tasks: `8`
- execution_accuracy_pct: `60.0`

### Category Counts
- `wrong_result`: `8`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (8): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-25 15:21:49Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `5`
- execution_accuracy_pct: `75.0`

### Category Counts
- `wrong_result`: `5`

### Task Examples
- `wrong_result`:
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error
  - pg_005: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (5): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-25 15:28:38Z)
- mode: `zero-shot`
- total_tasks: `20`
- total_error_tasks: `12`
- execution_accuracy_pct: `40.0`

### Category Counts
- `wrong_result`: `12`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_006: ex=0 without execution error
  - pg_007: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (12): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-25 15:29:37Z)
- mode: `few-shot`
- total_tasks: `20`
- total_error_tasks: `8`
- execution_accuracy_pct: `60.0`

### Category Counts
- `wrong_result`: `8`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (8): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-25 15:33:43Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `5`
- execution_accuracy_pct: `75.0`

### Category Counts
- `wrong_result`: `5`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_003: ex=0 without execution error
  - pg_005: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (5): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-25 16:18:56Z)
- mode: `zero-shot`
- total_tasks: `20`
- total_error_tasks: `13`
- execution_accuracy_pct: `35.0`

### Category Counts
- `wrong_result`: `13`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_006: ex=0 without execution error
  - pg_007: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (13): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-25 16:19:54Z)
- mode: `few-shot`
- total_tasks: `20`
- total_error_tasks: `8`
- execution_accuracy_pct: `60.0`

### Category Counts
- `wrong_result`: `8`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (8): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-25 16:24:15Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `4`
- execution_accuracy_pct: `80.0`

### Category Counts
- `wrong_result`: `4`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_003: ex=0 without execution error
  - pg_009: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (4): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-25 16:44:43Z)
- mode: `zero-shot`
- total_tasks: `20`
- total_error_tasks: `13`
- execution_accuracy_pct: `35.0`

### Category Counts
- `wrong_result`: `13`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_006: ex=0 without execution error
  - pg_007: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (13): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-25 16:45:42Z)
- mode: `few-shot`
- total_tasks: `20`
- total_error_tasks: `8`
- execution_accuracy_pct: `60.0`

### Category Counts
- `wrong_result`: `8`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (8): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-25 16:49:56Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `4`
- execution_accuracy_pct: `80.0`

### Category Counts
- `wrong_result`: `4`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_005: ex=0 without execution error
  - pg_009: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (4): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-25 16:50:55Z)
- mode: `zero-shot`
- total_tasks: `20`
- total_error_tasks: `13`
- execution_accuracy_pct: `35.0`

### Category Counts
- `wrong_result`: `13`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_006: ex=0 without execution error
  - pg_007: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (13): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-25 16:51:54Z)
- mode: `few-shot`
- total_tasks: `20`
- total_error_tasks: `8`
- execution_accuracy_pct: `60.0`

### Category Counts
- `wrong_result`: `8`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (8): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-25 16:56:34Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `5`
- execution_accuracy_pct: `75.0`

### Category Counts
- `wrong_result`: `5`

### Task Examples
- `wrong_result`:
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error
  - pg_009: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (5): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-25 16:57:33Z)
- mode: `zero-shot`
- total_tasks: `20`
- total_error_tasks: `12`
- execution_accuracy_pct: `40.0`

### Category Counts
- `wrong_result`: `12`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_006: ex=0 without execution error
  - pg_007: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (12): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-25 16:58:33Z)
- mode: `few-shot`
- total_tasks: `20`
- total_error_tasks: `8`
- execution_accuracy_pct: `60.0`

### Category Counts
- `wrong_result`: `8`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (8): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-25 17:02:57Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `5`
- execution_accuracy_pct: `75.0`

### Category Counts
- `wrong_result`: `5`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_003: ex=0 without execution error
  - pg_009: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (5): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-25 17:03:56Z)
- mode: `zero-shot`
- total_tasks: `20`
- total_error_tasks: `13`
- execution_accuracy_pct: `35.0`

### Category Counts
- `wrong_result`: `13`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_006: ex=0 without execution error
  - pg_007: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (13): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-25 17:04:56Z)
- mode: `few-shot`
- total_tasks: `20`
- total_error_tasks: `8`
- execution_accuracy_pct: `60.0`

### Category Counts
- `wrong_result`: `8`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (8): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-25 17:09:27Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `5`
- execution_accuracy_pct: `75.0`

### Category Counts
- `wrong_result`: `5`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_005: ex=0 without execution error
  - pg_009: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (5): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-25 17:10:26Z)
- mode: `zero-shot`
- total_tasks: `20`
- total_error_tasks: `12`
- execution_accuracy_pct: `40.0`

### Category Counts
- `wrong_result`: `11`
- `execution_error`: `1`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_007: ex=0 without execution error
  - pg_008: ex=0 without execution error
- `execution_error`:
  - pg_006: psql:<stdin>:28: ERROR:  column "l.id" must appear in the GROUP BY clause or be used in an aggregate function
LINE 20:     l.id AS lote,
             ^

### Suggested Interventions
- `wrong_result` (11): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `execution_error` (1): Investigar categoria e adicionar regra/few-shot especifico.

## Auto Taxonomy (2026-04-25 17:11:25Z)
- mode: `few-shot`
- total_tasks: `20`
- total_error_tasks: `8`
- execution_accuracy_pct: `60.0`

### Category Counts
- `wrong_result`: `8`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (8): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-25 17:15:52Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `5`
- execution_accuracy_pct: `75.0`

### Category Counts
- `wrong_result`: `5`

### Task Examples
- `wrong_result`:
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error
  - pg_005: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (5): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-25 21:11:35Z)
- mode: `zero-shot`
- total_tasks: `30`
- total_error_tasks: `29`
- execution_accuracy_pct: `3.33`

### Category Counts
- `wrong_result`: `23`
- `execution_error`: `5`
- `schema_grounding_error`: `1`

### Task Examples
- `wrong_result`:
  - vs_001: ex=0 without execution error
  - vs_004: ex=0 without execution error
  - vs_005: ex=0 without execution error
- `execution_error`:
  - vs_002: psql:<stdin>:17: ERROR:  missing FROM-clause entry for table "k"
LINE 13:     AND k.name_kpi = 'consumo_medio'
                 ^
  - vs_003: psql:<stdin>:9: ERROR:  missing FROM-clause entry for table "k"
LINE 7:   AND k.name_kpi = 'preco_leite'
              ^
  - vs_021: psql:<stdin>:16: ERROR:  missing FROM-clause entry for table "l"
LINE 2:     l.id AS lote_id,
            ^
- `schema_grounding_error`:
  - vs_022: psql:<stdin>:17: ERROR:  column m.is_backfill does not exist
LINE 15:     AND m.is_backfill = TRUE
                 ^

### Suggested Interventions
- `wrong_result` (23): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `execution_error` (5): Investigar categoria e adicionar regra/few-shot especifico.
- `schema_grounding_error` (1): Aumentar grounding de schema e mapeamentos KPI; reforcar colunas permitidas.

## Auto Taxonomy (2026-04-25 21:13:23Z)
- mode: `few-shot`
- total_tasks: `30`
- total_error_tasks: `26`
- execution_accuracy_pct: `13.33`

### Category Counts
- `wrong_result`: `21`
- `schema_grounding_error`: `4`
- `execution_error`: `1`

### Task Examples
- `wrong_result`:
  - vs_002: ex=0 without execution error
  - vs_003: ex=0 without execution error
  - vs_005: ex=0 without execution error
- `schema_grounding_error`:
  - vs_010: psql:<stdin>:17: ERROR:  column "name_kpi" does not exist
LINE 10:   WHERE name_kpi IN ('Gordura', 'Proteína')
                 ^
DETAIL:  There is a column named "name_kpi" in table "k1", but it cannot be referenced fro
  - vs_022: psql:<stdin>:10: ERROR:  column m.flag_recomposicao_historico does not exist
LINE 9:   AND m.flag_recomposicao_historico = TRUE
              ^
  - vs_023: psql:<stdin>:10: ERROR:  relation "public.qualidade" does not exist
LINE 6: JOIN public.qualidade q ON q.id_measure = m.id
             ^
- `execution_error`:
  - vs_004: psql:<stdin>:10: ERROR:  missing FROM-clause entry for table "k"
LINE 7:   AND k.name_kpi = 'Preço do Leite'
              ^

### Suggested Interventions
- `wrong_result` (21): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `schema_grounding_error` (4): Aumentar grounding de schema e mapeamentos KPI; reforcar colunas permitidas.
- `execution_error` (1): Investigar categoria e adicionar regra/few-shot especifico.

## Runtime Event
- [2026-04-25 21:15:30Z] mode=`agent` task=`vs_006` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: Resultado vazio (0 linhas).; repair_attempt_1: Resultado vazio (0 linhas).. Revise joins, nomes de coluna e filtros.`

## Runtime Event
- [2026-04-25 21:16:38Z] mode=`agent` task=`vs_009` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: Resultado vazio (0 linhas).; candidate_2: Resultado vazio (0 linhas).. Revise joins, nomes de coluna e filtros.`

## Runtime Event
- [2026-04-25 21:18:04Z] mode=`agent` task=`vs_013` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: Resultado vazio (0 linhas).; candidate_2: Resultado vazio (0 linhas).. Revise joins, nomes de coluna e filtros.`

## Runtime Event
- [2026-04-25 21:20:23Z] mode=`agent` task=`vs_017` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: Resultado vazio (0 linhas).; candidate_2: Resultado vazio (0 linhas).. Revise joins, nomes de coluna e filtros.`

## Runtime Event
- [2026-04-25 21:21:30Z] mode=`agent` task=`vs_019` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: Resultado vazio (0 linhas).; candidate_2: Resultado vazio (0 linhas).. Revise joins, nomes de coluna e filtros.`

## Runtime Event
- [2026-04-25 21:22:35Z] mode=`agent` task=`vs_021` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: Resultado vazio (0 linhas).; repair_attempt_1: pergunta 'por lote' com agregacao requer GROUP BY lote. Revise joins, nomes de coluna e filtros.`

## Auto Taxonomy (2026-04-25 21:39:11Z)
- mode: `agent`
- total_tasks: `30`
- total_error_tasks: `28`
- execution_accuracy_pct: `6.67`

### Category Counts
- `missing_prediction`: `15`
- `wrong_result`: `13`

### Task Examples
- `missing_prediction`:
  - vs_006: missing prediction artifact
  - vs_009: missing prediction artifact
  - vs_013: missing prediction artifact
- `wrong_result`:
  - vs_001: ex=0 without execution error
  - vs_002: ex=0 without execution error
  - vs_003: ex=0 without execution error

### Suggested Interventions
- `missing_prediction` (15): Garantir isolamento por output-dir para evitar mistura de artefatos.
- `wrong_result` (13): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-25 22:22:07Z)
- mode: `zero-shot`
- total_tasks: `30`
- total_error_tasks: `29`
- execution_accuracy_pct: `3.33`

### Category Counts
- `wrong_result`: `23`
- `execution_error`: `5`
- `schema_grounding_error`: `1`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_004: ex=0 without execution error
  - pg_005: ex=0 without execution error
- `execution_error`:
  - pg_002: psql:<stdin>:17: ERROR:  missing FROM-clause entry for table "k"
LINE 13:     AND k.name_kpi = 'consumo_medio'
                 ^
  - pg_003: psql:<stdin>:9: ERROR:  missing FROM-clause entry for table "k"
LINE 7:   AND k.name_kpi = 'preco_leite'
              ^
  - pg_021: psql:<stdin>:14: ERROR:  missing FROM-clause entry for table "l"
LINE 2:     l.id AS lote_id,
            ^
- `schema_grounding_error`:
  - pg_022: psql:<stdin>:17: ERROR:  column m.is_backfill does not exist
LINE 15:     AND m.is_backfill = TRUE
                 ^

### Suggested Interventions
- `wrong_result` (23): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `execution_error` (5): Investigar categoria e adicionar regra/few-shot especifico.
- `schema_grounding_error` (1): Aumentar grounding de schema e mapeamentos KPI; reforcar colunas permitidas.

## Auto Taxonomy (2026-04-25 22:23:36Z)
- mode: `few-shot`
- total_tasks: `30`
- total_error_tasks: `26`
- execution_accuracy_pct: `13.33`

### Category Counts
- `wrong_result`: `22`
- `schema_grounding_error`: `3`
- `execution_error`: `1`

### Task Examples
- `wrong_result`:
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error
  - pg_004: ex=0 without execution error
- `schema_grounding_error`:
  - pg_022: psql:<stdin>:10: ERROR:  column m.flag_recomposicao_historico does not exist
LINE 9:   AND m.flag_recomposicao_historico = TRUE
              ^
  - pg_023: psql:<stdin>:10: ERROR:  relation "public.qualidade" does not exist
LINE 6: JOIN public.qualidade q ON q.id = m.id_qualidade_mea
             ^
  - pg_025: psql:<stdin>:9: ERROR:  column m.quality_note does not exist
LINE 3:        m.quality_note AS nota_qualidade
               ^
- `execution_error`:
  - pg_030: psql:<stdin>:7: ERROR:  column "dado_complementar.data_ref" must appear in the GROUP BY clause or be used in an aggregate function
LINE 3:        data_ref
               ^

### Suggested Interventions
- `wrong_result` (22): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `schema_grounding_error` (3): Aumentar grounding de schema e mapeamentos KPI; reforcar colunas permitidas.
- `execution_error` (1): Investigar categoria e adicionar regra/few-shot especifico.

## Runtime Event
- [2026-04-25 22:25:30Z] mode=`agent` task=`pg_006` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: Resultado vazio (0 linhas).; repair_attempt_1: Resultado vazio (0 linhas).. Revise joins, nomes de coluna e filtros.`

## Runtime Event
- [2026-04-25 22:26:33Z] mode=`agent` task=`pg_009` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: Resultado vazio (0 linhas).; candidate_2: Resultado vazio (0 linhas).. Revise joins, nomes de coluna e filtros.`

## Runtime Event
- [2026-04-25 22:27:59Z] mode=`agent` task=`pg_013` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: Resultado vazio (0 linhas).; candidate_2: Resultado vazio (0 linhas).. Revise joins, nomes de coluna e filtros.`

## Runtime Event
- [2026-04-25 22:29:13Z] mode=`agent` task=`pg_015` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: Resultado vazio (0 linhas).; candidate_2: Resultado vazio (0 linhas).. Revise joins, nomes de coluna e filtros.`

## Auto Taxonomy (2026-04-25 22:48:03Z)
- mode: `agent`
- total_tasks: `30`
- total_error_tasks: `30`
- execution_accuracy_pct: `0.0`

### Category Counts
- `missing_prediction`: `18`
- `wrong_result`: `12`

### Task Examples
- `missing_prediction`:
  - pg_006: missing prediction artifact
  - pg_009: missing prediction artifact
  - pg_013: missing prediction artifact
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error

### Suggested Interventions
- `missing_prediction` (18): Garantir isolamento por output-dir para evitar mistura de artefatos.
- `wrong_result` (12): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-25 23:14:58Z)
- mode: `agent`
- total_tasks: `30`
- total_error_tasks: `29`
- execution_accuracy_pct: `3.33`

### Category Counts
- `wrong_result`: `21`
- `missing_prediction`: `8`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error
- `missing_prediction`:
  - pg_023: missing prediction artifact
  - pg_024: missing prediction artifact
  - pg_025: missing prediction artifact

### Suggested Interventions
- `wrong_result` (21): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (8): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Auto Taxonomy (2026-04-25 23:16:56Z)
- mode: `agent`
- total_tasks: `30`
- total_error_tasks: `29`
- execution_accuracy_pct: `3.33`

### Category Counts
- `wrong_result`: `29`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (29): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-26 13:47:10Z)
- mode: `zero-shot`
- total_tasks: `30`
- total_error_tasks: `29`
- execution_accuracy_pct: `3.33`

### Category Counts
- `wrong_result`: `22`
- `execution_error`: `4`
- `schema_grounding_error`: `3`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_005: ex=0 without execution error
  - pg_006: ex=0 without execution error
- `execution_error`:
  - pg_002: psql:<stdin>:15: ERROR:  missing FROM-clause entry for table "k"
LINE 13:     AND k.name_kpi = 'consumo_medio'
                 ^
  - pg_003: psql:<stdin>:9: ERROR:  missing FROM-clause entry for table "k"
LINE 7:   AND k.name_kpi = 'preco_leite'
              ^
  - pg_004: psql:<stdin>:10: ERROR:  missing FROM-clause entry for table "k"
LINE 7:   AND k.name_kpi = 'preco_leite'
              ^
- `schema_grounding_error`:
  - pg_021: psql:<stdin>:18: ERROR:  column m.quality_score does not exist
LINE 4:     AVG(m.quality_score) AS avg_quality_score
                ^
  - pg_022: psql:<stdin>:17: ERROR:  column m.is_backfill does not exist
LINE 15:     AND m.is_backfill = TRUE
                 ^
  - pg_024: psql:<stdin>:27: ERROR:  column m.quality_score does not exist
LINE 5:         AVG(m.quality_score) AS avg_quality_score
                    ^

### Suggested Interventions
- `wrong_result` (22): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `execution_error` (4): Investigar categoria e adicionar regra/few-shot especifico.
- `schema_grounding_error` (3): Aumentar grounding de schema e mapeamentos KPI; reforcar colunas permitidas.

## Auto Taxonomy (2026-04-26 13:48:39Z)
- mode: `few-shot`
- total_tasks: `30`
- total_error_tasks: `26`
- execution_accuracy_pct: `13.33`

### Category Counts
- `wrong_result`: `23`
- `schema_grounding_error`: `2`
- `execution_error`: `1`

### Task Examples
- `wrong_result`:
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error
  - pg_004: ex=0 without execution error
- `schema_grounding_error`:
  - pg_022: psql:<stdin>:10: ERROR:  column m.flag_recomposicao_historico does not exist
LINE 9:   AND m.flag_recomposicao_historico = TRUE
              ^
  - pg_025: psql:<stdin>:9: ERROR:  column m.quality_note does not exist
LINE 3:        m.quality_note AS nota_qualidade
               ^
- `execution_error`:
  - pg_023: psql:<stdin>:7: ERROR:  missing FROM-clause entry for table "k"
LINE 5:   AND k.name_kpi = 'Consumo'
              ^

### Suggested Interventions
- `wrong_result` (23): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `schema_grounding_error` (2): Aumentar grounding de schema e mapeamentos KPI; reforcar colunas permitidas.
- `execution_error` (1): Investigar categoria e adicionar regra/few-shot especifico.

## Runtime Event
- [2026-04-26 14:03:33Z] mode=`agent` task=`pg_023` success=`False` category=`output_contract_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: top-N de valores requer colunas de contexto (ex.: lote,data,valor).; repair_attempt_1: pergunta de recencia singular deve retornar apenas metrica e data. Revise joins, `

## Runtime Event
- [2026-04-26 14:04:28Z] mode=`agent` task=`pg_025` success=`False` category=`generation_failure` validated=`False` retry_count=`3` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 3 tentativas.`

## Auto Taxonomy (2026-04-26 14:05:35Z)
- mode: `agent`
- total_tasks: `30`
- total_error_tasks: `29`
- execution_accuracy_pct: `3.33`

### Category Counts
- `wrong_result`: `27`
- `missing_prediction`: `2`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error
- `missing_prediction`:
  - pg_023: missing prediction artifact
  - pg_025: missing prediction artifact

### Suggested Interventions
- `wrong_result` (27): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (2): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Runtime Event
- [2026-04-26 15:00:00Z] mode=`agent` task=`pg_023` success=`False` category=`output_contract_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: top-N de valores requer colunas de contexto (ex.: lote,data,valor).; repair_attempt_1: pergunta de recencia singular deve retornar apenas metrica e data. Revise joins, `

## Auto Taxonomy (2026-04-26 15:01:25Z)
- mode: `agent`
- total_tasks: `30`
- total_error_tasks: `27`
- execution_accuracy_pct: `10.0`

### Category Counts
- `wrong_result`: `26`
- `missing_prediction`: `1`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error
- `missing_prediction`:
  - pg_023: missing prediction artifact

### Suggested Interventions
- `wrong_result` (26): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (1): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Auto Taxonomy (2026-04-26 15:26:20Z)
- mode: `zero-shot`
- total_tasks: `20`
- total_error_tasks: `20`
- execution_accuracy_pct: `0.0`

### Category Counts
- `wrong_result`: `20`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (20): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-26 15:27:20Z)
- mode: `few-shot`
- total_tasks: `20`
- total_error_tasks: `20`
- execution_accuracy_pct: `0.0`

### Category Counts
- `wrong_result`: `20`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (20): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-26 15:32:32Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `20`
- execution_accuracy_pct: `0.0`

### Category Counts
- `wrong_result`: `20`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (20): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-26 15:49:17Z)
- mode: `zero-shot`
- total_tasks: `20`
- total_error_tasks: `20`
- execution_accuracy_pct: `0.0`

### Category Counts
- `wrong_result`: `20`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (20): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-26 15:50:18Z)
- mode: `few-shot`
- total_tasks: `20`
- total_error_tasks: `20`
- execution_accuracy_pct: `0.0`

### Category Counts
- `wrong_result`: `20`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (20): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Runtime Event
- [2026-04-26 15:51:23Z] mode=`agent` task=`pg_002` success=`False` category=`output_contract_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: pergunta escalar requer exatamente 1 linha e 1 coluna.; repair_attempt_1: SQL não inclui KPI canônico esperado: Total Feed Cost.. Revise joins, nomes de coluna e filtro`

## Auto Taxonomy (2026-04-26 15:56:02Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `20`
- execution_accuracy_pct: `0.0`

### Category Counts
- `wrong_result`: `19`
- `output_contract_error`: `1`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_003: ex=0 without execution error
  - pg_004: ex=0 without execution error
- `output_contract_error`:
  - pg_002: Falha de execução SQL. Último erro: candidate_1: contrato de resultado: pergunta escalar requer exatamente 1 linha e 1 coluna.; repair_attempt_1: SQL não inclui KPI canônico esperado: Total Feed Cost.. Revise joins, nome

### Suggested Interventions
- `wrong_result` (19): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `output_contract_error` (1): Reforcar prompt/few-shot de shape/ordem/alias; validar contrato antes de aceitar SQL.

## Auto Taxonomy (2026-04-26 16:00:31Z)
- mode: `zero-shot`
- total_tasks: `20`
- total_error_tasks: `13`
- execution_accuracy_pct: `35.0`

### Category Counts
- `wrong_result`: `12`
- `execution_error`: `1`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_007: ex=0 without execution error
  - pg_008: ex=0 without execution error
- `execution_error`:
  - pg_006: psql:<stdin>:28: ERROR:  column "l.id" must appear in the GROUP BY clause or be used in an aggregate function
LINE 20:     l.id AS lote,
             ^

### Suggested Interventions
- `wrong_result` (12): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `execution_error` (1): Investigar categoria e adicionar regra/few-shot especifico.

## Auto Taxonomy (2026-04-26 16:01:31Z)
- mode: `few-shot`
- total_tasks: `20`
- total_error_tasks: `8`
- execution_accuracy_pct: `60.0`

### Category Counts
- `wrong_result`: `8`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (8): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Runtime Event
- [2026-04-26 16:02:35Z] mode=`agent` task=`pg_002` success=`False` category=`output_contract_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: pergunta escalar requer exatamente 1 linha e 1 coluna.; repair_attempt_1: SQL não inclui KPI canônico esperado: pro.. Revise joins, nomes de coluna e filtros.`

## Auto Taxonomy (2026-04-26 16:08:16Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `11`
- execution_accuracy_pct: `45.0`

### Category Counts
- `wrong_result`: `10`
- `missing_prediction`: `1`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_006: ex=0 without execution error
  - pg_007: ex=0 without execution error
- `missing_prediction`:
  - pg_002: missing prediction artifact

### Suggested Interventions
- `wrong_result` (10): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (1): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Auto Taxonomy (2026-04-26 16:14:03Z)
- mode: `zero-shot`
- total_tasks: `20`
- total_error_tasks: `13`
- execution_accuracy_pct: `35.0`

### Category Counts
- `wrong_result`: `12`
- `execution_error`: `1`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_006: ex=0 without execution error
  - pg_007: ex=0 without execution error
- `execution_error`:
  - pg_008: psql:<stdin>:9: ERROR:  missing FROM-clause entry for table "lote"
LINE 7:   AND lote.name = 'D'
              ^

### Suggested Interventions
- `wrong_result` (12): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `execution_error` (1): Investigar categoria e adicionar regra/few-shot especifico.

## Auto Taxonomy (2026-04-26 16:15:02Z)
- mode: `few-shot`
- total_tasks: `20`
- total_error_tasks: `8`
- execution_accuracy_pct: `60.0`

### Category Counts
- `wrong_result`: `8`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (8): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-26 16:20:05Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `11`
- execution_accuracy_pct: `45.0`

### Category Counts
- `wrong_result`: `11`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_006: ex=0 without execution error
  - pg_007: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (11): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-26 16:37:02Z)
- mode: `zero-shot`
- total_tasks: `20`
- total_error_tasks: `12`
- execution_accuracy_pct: `40.0`

### Category Counts
- `wrong_result`: `12`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_006: ex=0 without execution error
  - pg_007: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (12): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-26 16:38:02Z)
- mode: `few-shot`
- total_tasks: `20`
- total_error_tasks: `8`
- execution_accuracy_pct: `60.0`

### Category Counts
- `wrong_result`: `8`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (8): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-26 16:42:55Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `6`
- execution_accuracy_pct: `70.0`

### Category Counts
- `wrong_result`: `6`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_009: ex=0 without execution error
  - pg_012: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (6): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-26 17:00:18Z)
- mode: `zero-shot`
- total_tasks: `20`
- total_error_tasks: `12`
- execution_accuracy_pct: `40.0`

### Category Counts
- `wrong_result`: `12`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_006: ex=0 without execution error
  - pg_007: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (12): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-26 17:01:18Z)
- mode: `few-shot`
- total_tasks: `20`
- total_error_tasks: `8`
- execution_accuracy_pct: `60.0`

### Category Counts
- `wrong_result`: `8`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (8): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-26 17:05:41Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `6`
- execution_accuracy_pct: `70.0`

### Category Counts
- `wrong_result`: `6`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_006: ex=0 without execution error
  - pg_009: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (6): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-26 17:13:54Z)
- mode: `zero-shot`
- total_tasks: `20`
- total_error_tasks: `13`
- execution_accuracy_pct: `35.0`

### Category Counts
- `wrong_result`: `13`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_006: ex=0 without execution error
  - pg_007: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (13): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-26 17:14:55Z)
- mode: `few-shot`
- total_tasks: `20`
- total_error_tasks: `8`
- execution_accuracy_pct: `60.0`

### Category Counts
- `wrong_result`: `8`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (8): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Runtime Event
- [2026-04-26 17:18:04Z] mode=`agent` task=`pg_012` success=`False` category=`output_contract_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: pergunta escalar requer exatamente 1 linha e 1 coluna.; repair_attempt_1: pergunta de maior entre grupos deve finalizar em 1 linha (LIMIT 1 ou MAX).. Revise joins, nome`

## Auto Taxonomy (2026-04-26 17:19:52Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `3`
- execution_accuracy_pct: `85.0`

### Category Counts
- `wrong_result`: `2`
- `missing_prediction`: `1`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_009: ex=0 without execution error
- `missing_prediction`:
  - pg_012: missing prediction artifact

### Suggested Interventions
- `wrong_result` (2): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (1): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Auto Taxonomy (2026-04-26 17:24:34Z)
- mode: `zero-shot`
- total_tasks: `30`
- total_error_tasks: `29`
- execution_accuracy_pct: `3.33`

### Category Counts
- `wrong_result`: `23`
- `execution_error`: `3`
- `schema_grounding_error`: `3`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_004: ex=0 without execution error
- `execution_error`:
  - pg_003: psql:<stdin>:9: ERROR:  missing FROM-clause entry for table "k"
LINE 7:   AND k.name_kpi = 'preco_leite'
              ^
  - pg_009: psql:<stdin>:7: ERROR:  missing FROM-clause entry for table "k"
LINE 5: WHERE f.name = 'Parousia' AND k.name_kpi = 'preco_leite'
                                      ^
  - pg_027: psql:<stdin>:5: ERROR:  column "dado_complementar.value" must appear in the GROUP BY clause or be used in an aggregate function
LINE 1: SELECT atributo, MAX(data_ref) AS data_ref, value
                                  
- `schema_grounding_error`:
  - pg_021: psql:<stdin>:18: ERROR:  column m.quality_score does not exist
LINE 4:     AVG(m.quality_score) AS avg_quality_score
                ^
  - pg_022: psql:<stdin>:17: ERROR:  column m.is_backfill does not exist
LINE 15:     AND m.is_backfill = TRUE
                 ^
  - pg_024: psql:<stdin>:27: ERROR:  column m.quality_score does not exist
LINE 5:         AVG(m.quality_score) AS avg_quality_score
                    ^

### Suggested Interventions
- `wrong_result` (23): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `execution_error` (3): Investigar categoria e adicionar regra/few-shot especifico.
- `schema_grounding_error` (3): Aumentar grounding de schema e mapeamentos KPI; reforcar colunas permitidas.

## Auto Taxonomy (2026-04-26 17:26:04Z)
- mode: `few-shot`
- total_tasks: `30`
- total_error_tasks: `26`
- execution_accuracy_pct: `13.33`

### Category Counts
- `wrong_result`: `23`
- `schema_grounding_error`: `3`

### Task Examples
- `wrong_result`:
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error
  - pg_004: ex=0 without execution error
- `schema_grounding_error`:
  - pg_022: psql:<stdin>:10: ERROR:  column m.flag_recomposicao_historico does not exist
LINE 9:   AND m.flag_recomposicao_historico = TRUE
              ^
  - pg_023: psql:<stdin>:10: ERROR:  relation "public.qualidade" does not exist
LINE 6: JOIN public.qualidade q ON q.id_measure = m.id
             ^
  - pg_025: psql:<stdin>:9: ERROR:  column m.quality_note does not exist
LINE 3:        m.quality_note AS nota_qualidade
               ^

### Suggested Interventions
- `wrong_result` (23): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `schema_grounding_error` (3): Aumentar grounding de schema e mapeamentos KPI; reforcar colunas permitidas.

## Runtime Event
- [2026-04-26 17:29:46Z] mode=`agent` task=`pg_009` success=`False` category=`schema_grounding_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: psql:<stdin>:11: ERROR:  column "data_record" does not exist
LINE 10: ORDER BY valor DESC, data_record DESC
                              ^
HINT:  Perhaps you meant to reference the column "m`

## Runtime Event
- [2026-04-28 10:35:32Z] mode=`agent` task=`pg_012` success=`False` category=`output_contract_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: pergunta escalar requer exatamente 1 linha e 1 coluna.; repair_attempt_1: pergunta de maior entre grupos deve finalizar em 1 linha (LIMIT 1 ou MAX).. Revise joins, nome`

## Auto Taxonomy (2026-04-28 10:37:31Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `7`
- execution_accuracy_pct: `65.0`

### Category Counts
- `wrong_result`: `6`
- `missing_prediction`: `1`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_006: ex=0 without execution error
  - pg_009: ex=0 without execution error
- `missing_prediction`:
  - pg_012: missing prediction artifact

### Suggested Interventions
- `wrong_result` (6): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (1): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Runtime Event
- [2026-04-28 10:43:07Z] mode=`agent` task=`pg_012` success=`False` category=`output_contract_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: recencia por grupo requer ao menos 3 colunas (grupo,data,valor).; repair_attempt_1: pergunta de maior entre grupos deve finalizar em 1 linha (LIMIT 1 ou MAX).. Revise j`

## Auto Taxonomy (2026-04-28 10:44:49Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `5`
- execution_accuracy_pct: `75.0`

### Category Counts
- `wrong_result`: `4`
- `missing_prediction`: `1`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_007: ex=0 without execution error
  - pg_009: ex=0 without execution error
- `missing_prediction`:
  - pg_012: missing prediction artifact

### Suggested Interventions
- `wrong_result` (4): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (1): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Runtime Event
- [2026-04-28 10:49:03Z] mode=`agent` task=`pg_012` success=`False` category=`output_contract_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: recencia por grupo requer ao menos 3 colunas (grupo,data,valor).; repair_attempt_1: pergunta de maior entre grupos deve finalizar em 1 linha (LIMIT 1 ou MAX).. Revise j`

## Auto Taxonomy (2026-04-28 10:50:46Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `6`
- execution_accuracy_pct: `70.0`

### Category Counts
- `wrong_result`: `5`
- `missing_prediction`: `1`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_003: ex=0 without execution error
  - pg_009: ex=0 without execution error
- `missing_prediction`:
  - pg_012: missing prediction artifact

### Suggested Interventions
- `wrong_result` (5): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (1): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Runtime Event
- [2026-04-28 10:54:59Z] mode=`agent` task=`pg_012` success=`False` category=`output_contract_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: recencia por grupo requer ao menos 3 colunas (grupo,data,valor).; repair_attempt_1: pergunta de maior entre grupos deve finalizar em 1 linha (LIMIT 1 ou MAX).. Revise j`

## Runtime Event
- [2026-04-28 10:56:27Z] mode=`agent` task=`pg_015` success=`False` category=`output_contract_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: pergunta escalar requer exatamente 1 linha e 1 coluna.; candidate_2: psql:<stdin>:16: ERROR:  column "lote" does not exist
LINE 15: SELECT MAX(CASE WHEN lote = 'Lote A'`

## Auto Taxonomy (2026-04-28 10:57:27Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `7`
- execution_accuracy_pct: `65.0`

### Category Counts
- `wrong_result`: `5`
- `missing_prediction`: `2`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_009: ex=0 without execution error
  - pg_014: ex=0 without execution error
- `missing_prediction`:
  - pg_012: missing prediction artifact
  - pg_015: missing prediction artifact

### Suggested Interventions
- `wrong_result` (5): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (2): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Runtime Event
- [2026-04-28 15:35:15Z] mode=`agent` task=`pg_012` success=`False` category=`output_contract_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: pergunta escalar requer exatamente 1 linha e 1 coluna.; repair_attempt_1: pergunta de maior entre grupos deve finalizar em 1 linha (LIMIT 1 ou MAX).. Revise joins, nome`

## Auto Taxonomy (2026-04-28 15:37:06Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `6`
- execution_accuracy_pct: `70.0`

### Category Counts
- `wrong_result`: `5`
- `missing_prediction`: `1`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_009: ex=0 without execution error
  - pg_014: ex=0 without execution error
- `missing_prediction`:
  - pg_012: missing prediction artifact

### Suggested Interventions
- `wrong_result` (5): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (1): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Runtime Event
- [2026-04-28 15:41:35Z] mode=`agent` task=`pg_012` success=`False` category=`output_contract_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: recencia por grupo requer ao menos 3 colunas (grupo,data,valor).; repair_attempt_1: pergunta de maior entre grupos deve finalizar em 1 linha (LIMIT 1 ou MAX).. Revise j`

## Auto Taxonomy (2026-04-28 15:43:25Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `6`
- execution_accuracy_pct: `70.0`

### Category Counts
- `wrong_result`: `5`
- `missing_prediction`: `1`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_009: ex=0 without execution error
  - pg_014: ex=0 without execution error
- `missing_prediction`:
  - pg_012: missing prediction artifact

### Suggested Interventions
- `wrong_result` (5): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (1): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Runtime Event
- [2026-04-28 15:55:28Z] mode=`agent` task=`pg_012` success=`False` category=`generation_failure` validated=`False` retry_count=`3` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 3 tentativas.`

## Runtime Event
- [2026-04-28 15:56:10Z] mode=`agent` task=`pg_014` success=`False` category=`generation_failure` validated=`False` retry_count=`3` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 3 tentativas.`

## Runtime Event
- [2026-04-28 15:56:55Z] mode=`agent` task=`pg_017` success=`False` category=`generation_failure` validated=`False` retry_count=`3` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 3 tentativas.`

## Auto Taxonomy (2026-04-28 15:57:42Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `7`
- execution_accuracy_pct: `65.0`

### Category Counts
- `wrong_result`: `4`
- `missing_prediction`: `3`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_009: ex=0 without execution error
  - pg_019: ex=0 without execution error
- `missing_prediction`:
  - pg_012: missing prediction artifact
  - pg_014: missing prediction artifact
  - pg_017: missing prediction artifact

### Suggested Interventions
- `wrong_result` (4): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (3): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Runtime Event
- [2026-04-28 16:01:01Z] mode=`agent` task=`pg_012` success=`False` category=`generation_failure` validated=`False` retry_count=`3` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 3 tentativas.`

## Runtime Event
- [2026-04-28 16:01:41Z] mode=`agent` task=`pg_014` success=`False` category=`generation_failure` validated=`False` retry_count=`3` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 3 tentativas.`

## Runtime Event
- [2026-04-28 16:02:35Z] mode=`agent` task=`pg_017` success=`False` category=`generation_failure` validated=`False` retry_count=`3` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 3 tentativas.`

## Auto Taxonomy (2026-04-28 16:03:16Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `7`
- execution_accuracy_pct: `65.0`

### Category Counts
- `wrong_result`: `4`
- `missing_prediction`: `3`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_009: ex=0 without execution error
  - pg_019: ex=0 without execution error
- `missing_prediction`:
  - pg_012: missing prediction artifact
  - pg_014: missing prediction artifact
  - pg_017: missing prediction artifact

### Suggested Interventions
- `wrong_result` (4): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (3): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Runtime Event
- [2026-04-28 16:09:47Z] mode=`agent` task=`pg_014` success=`False` category=`generation_failure` validated=`False` retry_count=`3` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 3 tentativas.`

## Runtime Event
- [2026-04-28 16:11:01Z] mode=`agent` task=`pg_017` success=`False` category=`generation_failure` validated=`False` retry_count=`3` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 3 tentativas.`

## Auto Taxonomy (2026-04-28 16:11:38Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `6`
- execution_accuracy_pct: `70.0`

### Category Counts
- `wrong_result`: `4`
- `missing_prediction`: `2`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_009: ex=0 without execution error
  - pg_019: ex=0 without execution error
- `missing_prediction`:
  - pg_014: missing prediction artifact
  - pg_017: missing prediction artifact

### Suggested Interventions
- `wrong_result` (4): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (2): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Runtime Event
- [2026-04-28 16:16:49Z] mode=`agent` task=`pg_014` success=`False` category=`generation_failure` validated=`False` retry_count=`3` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 3 tentativas.`

## Auto Taxonomy (2026-04-28 16:18:10Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `5`
- execution_accuracy_pct: `75.0`

### Category Counts
- `wrong_result`: `4`
- `missing_prediction`: `1`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_009: ex=0 without execution error
  - pg_019: ex=0 without execution error
- `missing_prediction`:
  - pg_014: missing prediction artifact

### Suggested Interventions
- `wrong_result` (4): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (1): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Runtime Event
- [2026-04-28 18:28:34Z] mode=`agent` task=`pg_014` success=`False` category=`sql_syntax_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: psql:<stdin>:13: ERROR:  syntax error at or near "LIMIT"
LINE 13: LIMIT 3 LIMIT 3;
                 ^; repair_attempt_1: psql:<stdin>:13: ERROR:  syntax error at or near "LIMIT"
LINE 13: LIMI`

## Auto Taxonomy (2026-04-28 18:29:47Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `5`
- execution_accuracy_pct: `75.0`

### Category Counts
- `wrong_result`: `4`
- `missing_prediction`: `1`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_009: ex=0 without execution error
  - pg_019: ex=0 without execution error
- `missing_prediction`:
  - pg_014: missing prediction artifact

### Suggested Interventions
- `wrong_result` (4): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (1): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Runtime Event
- [2026-04-28 18:33:44Z] mode=`agent` task=`pg_014` success=`False` category=`generation_failure` validated=`False` retry_count=`3` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 3 tentativas.`

## Auto Taxonomy (2026-04-28 18:35:08Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `5`
- execution_accuracy_pct: `75.0`

### Category Counts
- `wrong_result`: `4`
- `missing_prediction`: `1`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_009: ex=0 without execution error
  - pg_019: ex=0 without execution error
- `missing_prediction`:
  - pg_014: missing prediction artifact

### Suggested Interventions
- `wrong_result` (4): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (1): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Auto Taxonomy (2026-04-28 18:41:59Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `5`
- execution_accuracy_pct: `75.0`

### Category Counts
- `wrong_result`: `5`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_009: ex=0 without execution error
  - pg_014: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (5): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-28 18:44:47Z)
- mode: `zero-shot`
- total_tasks: `20`
- total_error_tasks: `13`
- execution_accuracy_pct: `35.0`

### Category Counts
- `wrong_result`: `10`
- `execution_error`: `3`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_007: ex=0 without execution error
  - pg_009: ex=0 without execution error
- `execution_error`:
  - pg_006: psql:<stdin>:29: ERROR:  column "l.id" must appear in the GROUP BY clause or be used in an aggregate function
LINE 19:     l.id AS lote,
             ^
  - pg_008: psql:<stdin>:9: ERROR:  missing FROM-clause entry for table "l"
LINE 7:   AND l.name = 'D'
              ^
  - pg_020: psql:<stdin>:21: ERROR:  missing FROM-clause entry for table "f"
LINE 14:     WHERE f.name = 'Parousia'
                   ^

### Suggested Interventions
- `wrong_result` (10): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `execution_error` (3): Investigar categoria e adicionar regra/few-shot especifico.

## Auto Taxonomy (2026-04-28 18:45:51Z)
- mode: `few-shot`
- total_tasks: `20`
- total_error_tasks: `6`
- execution_accuracy_pct: `70.0`

### Category Counts
- `wrong_result`: `6`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (6): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-28 18:50:59Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `5`
- execution_accuracy_pct: `75.0`

### Category Counts
- `wrong_result`: `5`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_009: ex=0 without execution error
  - pg_014: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (5): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-28 18:54:31Z)
- mode: `zero-shot`
- total_tasks: `20`
- total_error_tasks: `13`
- execution_accuracy_pct: `35.0`

### Category Counts
- `wrong_result`: `10`
- `execution_error`: `3`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_006: ex=0 without execution error
  - pg_007: ex=0 without execution error
- `execution_error`:
  - pg_013: psql:<stdin>:25: ERROR:  missing FROM-clause entry for table "f"
LINE 11:         f.name = 'Parousia'
                 ^
  - pg_015: psql:<stdin>:19: ERROR:  missing FROM-clause entry for table "k"
LINE 11:         AND k.name_kpi = 'Producao'
                     ^
  - pg_020: psql:<stdin>:21: ERROR:  missing FROM-clause entry for table "f"
LINE 14:     WHERE f.name = 'Parousia'
                   ^

### Suggested Interventions
- `wrong_result` (10): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `execution_error` (3): Investigar categoria e adicionar regra/few-shot especifico.

## Auto Taxonomy (2026-04-28 18:55:34Z)
- mode: `few-shot`
- total_tasks: `20`
- total_error_tasks: `6`
- execution_accuracy_pct: `70.0`

### Category Counts
- `wrong_result`: `6`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (6): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-28 19:00:16Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `5`
- execution_accuracy_pct: `75.0`

### Category Counts
- `wrong_result`: `5`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_009: ex=0 without execution error
  - pg_014: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (5): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-28 21:19:08Z)
- mode: `zero-shot`
- total_tasks: `30`
- total_error_tasks: `30`
- execution_accuracy_pct: `0.0`

### Category Counts
- `wrong_result`: `28`
- `execution_error`: `2`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error
- `execution_error`:
  - pg_010: psql:<stdin>:7: ERROR:  missing FROM-clause entry for table "k"
LINE 7: AND k.name_kpi = 'preco_leite';
            ^
  - pg_020: psql:<stdin>:13: ERROR:  missing FROM-clause entry for table "k"
LINE 8:     WHERE k.name_kpi = 'Ingestão'
                  ^

### Suggested Interventions
- `wrong_result` (28): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `execution_error` (2): Investigar categoria e adicionar regra/few-shot especifico.

## Auto Taxonomy (2026-04-28 21:20:37Z)
- mode: `few-shot`
- total_tasks: `30`
- total_error_tasks: `30`
- execution_accuracy_pct: `0.0`

### Category Counts
- `wrong_result`: `30`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (30): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Runtime Event
- [2026-04-28 21:35:03Z] mode=`agent` task=`pg_025` success=`False` category=`generation_failure` validated=`False` retry_count=`3` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 3 tentativas.`

## Runtime Event
- [2026-04-28 21:35:25Z] mode=`agent` task=`pg_026` success=`False` category=`generation_failure` validated=`False` retry_count=`3` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 3 tentativas.`

## Runtime Event
- [2026-04-28 21:35:55Z] mode=`agent` task=`pg_027` success=`False` category=`output_contract_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: top-N de valores requer colunas de contexto (ex.: lote,data,valor).; repair_attempt_1: top-5 requer LIMIT ou filtro por ranking. Revise joins, nomes de coluna e filtros`

## Runtime Event
- [2026-04-28 21:36:25Z] mode=`agent` task=`pg_028` success=`False` category=`generation_failure` validated=`False` retry_count=`3` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 3 tentativas.`

## Runtime Event
- [2026-04-28 21:37:04Z] mode=`agent` task=`pg_029` success=`False` category=`generation_failure` validated=`False` retry_count=`3` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 3 tentativas.`

## Runtime Event
- [2026-04-28 21:37:29Z] mode=`agent` task=`pg_030` success=`False` category=`generation_failure` validated=`False` retry_count=`3` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 3 tentativas.`

## Auto Taxonomy (2026-04-28 21:37:30Z)
- mode: `agent`
- total_tasks: `30`
- total_error_tasks: `30`
- execution_accuracy_pct: `0.0`

### Category Counts
- `wrong_result`: `24`
- `missing_prediction`: `6`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error
- `missing_prediction`:
  - pg_025: missing prediction artifact
  - pg_026: missing prediction artifact
  - pg_027: missing prediction artifact

### Suggested Interventions
- `wrong_result` (24): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (6): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Auto Taxonomy (2026-04-28 21:45:26Z)
- mode: `zero-shot`
- total_tasks: `20`
- total_error_tasks: `13`
- execution_accuracy_pct: `35.0`

### Category Counts
- `wrong_result`: `13`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_006: ex=0 without execution error
  - pg_007: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (13): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-28 21:46:32Z)
- mode: `few-shot`
- total_tasks: `20`
- total_error_tasks: `6`
- execution_accuracy_pct: `70.0`

### Category Counts
- `wrong_result`: `6`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (6): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-28 21:51:21Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `5`
- execution_accuracy_pct: `75.0`

### Category Counts
- `wrong_result`: `5`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_009: ex=0 without execution error
  - pg_014: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (5): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-28 21:54:20Z)
- mode: `zero-shot`
- total_tasks: `30`
- total_error_tasks: `30`
- execution_accuracy_pct: `0.0`

### Category Counts
- `wrong_result`: `28`
- `execution_error`: `2`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error
- `execution_error`:
  - pg_010: psql:<stdin>:7: ERROR:  missing FROM-clause entry for table "k"
LINE 7: AND k.name_kpi = 'preco_leite';
            ^
  - pg_020: psql:<stdin>:10: ERROR:  missing FROM-clause entry for table "k"
LINE 5:     WHERE k.name_kpi = 'Ingestão'
                  ^

### Suggested Interventions
- `wrong_result` (28): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `execution_error` (2): Investigar categoria e adicionar regra/few-shot especifico.

## Auto Taxonomy (2026-04-28 21:55:48Z)
- mode: `few-shot`
- total_tasks: `30`
- total_error_tasks: `30`
- execution_accuracy_pct: `0.0`

### Category Counts
- `wrong_result`: `30`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (30): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Runtime Event
- [2026-04-28 22:05:58Z] mode=`agent` task=`pg_019` success=`False` category=`generation_failure` validated=`False` retry_count=`3` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 3 tentativas.`

## Runtime Event
- [2026-04-28 22:10:30Z] mode=`agent` task=`pg_026` success=`False` category=`generation_failure` validated=`False` retry_count=`3` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 3 tentativas.`

## Runtime Event
- [2026-04-28 22:11:41Z] mode=`agent` task=`pg_028` success=`False` category=`generation_failure` validated=`False` retry_count=`3` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 3 tentativas.`

## Runtime Event
- [2026-04-28 22:12:20Z] mode=`agent` task=`pg_029` success=`False` category=`generation_failure` validated=`False` retry_count=`3` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 3 tentativas.`

## Runtime Event
- [2026-04-28 22:12:48Z] mode=`agent` task=`pg_030` success=`False` category=`generation_failure` validated=`False` retry_count=`3` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 3 tentativas.`

## Auto Taxonomy (2026-04-28 22:12:49Z)
- mode: `agent`
- total_tasks: `30`
- total_error_tasks: `30`
- execution_accuracy_pct: `0.0`

### Category Counts
- `wrong_result`: `25`
- `missing_prediction`: `5`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error
- `missing_prediction`:
  - pg_019: missing prediction artifact
  - pg_026: missing prediction artifact
  - pg_028: missing prediction artifact

### Suggested Interventions
- `wrong_result` (25): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (5): Garantir isolamento por output-dir para evitar mistura de artefatos.
