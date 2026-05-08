# Error Analysis: `qwen2.5-coder:14b`

Generated automatically on 2026-04-28T00:54:28.774326+00:00.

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


## Auto Taxonomy (2026-04-28 00:55:42Z)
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
  - pg_017: psql:<stdin>:12: ERROR:  missing FROM-clause entry for table "k"
LINE 10:     k.name_kpi = 'preco_leite'
             ^
  - pg_020: psql:<stdin>:5: ERROR:  missing FROM-clause entry for table "k"
LINE 4: WHERE k.name_kpi = 'Ingestão' AND m.value > 30
              ^

### Suggested Interventions
- `wrong_result` (28): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `execution_error` (2): Investigar categoria e adicionar regra/few-shot especifico.

## Auto Taxonomy (2026-04-28 00:57:03Z)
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

## Auto Taxonomy (2026-04-28 01:06:01Z)
- mode: `zero-shot`
- total_tasks: `20`
- total_error_tasks: `15`
- execution_accuracy_pct: `25.0`

### Category Counts
- `wrong_result`: `12`
- `execution_error`: `3`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_004: ex=0 without execution error
  - pg_007: ex=0 without execution error
- `execution_error`:
  - pg_006: psql:<stdin>:30: ERROR:  column "l.id" must appear in the GROUP BY clause or be used in an aggregate function
LINE 20:     l.id AS lote,
             ^
  - pg_008: psql:<stdin>:9: ERROR:  missing FROM-clause entry for table "l"
LINE 7:   AND l.name = 'D'
              ^
  - pg_020: psql:<stdin>:25: ERROR:  invalid input syntax for type numeric: "quality_score"
LINE 4:         meh.payload->>'quality_score'::numeric AS quality_sc...
                              ^

### Suggested Interventions
- `wrong_result` (12): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `execution_error` (3): Investigar categoria e adicionar regra/few-shot especifico.

## Auto Taxonomy (2026-04-28 01:07:01Z)
- mode: `few-shot`
- total_tasks: `20`
- total_error_tasks: `12`
- execution_accuracy_pct: `40.0`

### Category Counts
- `wrong_result`: `11`
- `schema_grounding_error`: `1`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_004: ex=0 without execution error
  - pg_008: ex=0 without execution error
- `schema_grounding_error`:
  - pg_013: psql:<stdin>:12: ERROR:  column d.farm_id does not exist
LINE 6: JOIN public.farm f ON f.id = d.farm_id
                                     ^

### Suggested Interventions
- `wrong_result` (11): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `schema_grounding_error` (1): Aumentar grounding de schema e mapeamentos KPI; reforcar colunas permitidas.

## Runtime Event
- [2026-04-28 01:10:30Z] mode=`agent` task=`pg_012` success=`False` category=`output_contract_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: pergunta escalar requer exatamente 1 linha e 1 coluna.; repair_attempt_1: pergunta de maior entre grupos deve finalizar em 1 linha (LIMIT 1 ou MAX).. Revise joins, nome`

## Auto Taxonomy (2026-04-28 01:12:42Z)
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
  - pg_004: ex=0 without execution error
  - pg_006: ex=0 without execution error
- `missing_prediction`:
  - pg_012: missing prediction artifact

### Suggested Interventions
- `wrong_result` (10): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (1): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Auto Taxonomy (2026-04-28 01:20:26Z)
- mode: `zero-shot`
- total_tasks: `20`
- total_error_tasks: `16`
- execution_accuracy_pct: `20.0`

### Category Counts
- `wrong_result`: `12`
- `execution_error`: `4`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_004: ex=0 without execution error
  - pg_007: ex=0 without execution error
- `execution_error`:
  - pg_006: psql:<stdin>:30: ERROR:  column "l.id" must appear in the GROUP BY clause or be used in an aggregate function
LINE 20:     l.id AS lote,
             ^
  - pg_008: psql:<stdin>:9: ERROR:  missing FROM-clause entry for table "l"
LINE 7:   AND l.name = 'D'
              ^
  - pg_012: psql:<stdin>:13: ERROR:  missing FROM-clause entry for table "k"
LINE 9:     WHERE f.name = 'Parousia' AND k.name_kpi = 'vaca_mastite...
                                          ^

### Suggested Interventions
- `wrong_result` (12): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `execution_error` (4): Investigar categoria e adicionar regra/few-shot especifico.

## Auto Taxonomy (2026-04-28 01:21:43Z)
- mode: `zero-shot`
- total_tasks: `30`
- total_error_tasks: `29`
- execution_accuracy_pct: `3.33`

### Category Counts
- `wrong_result`: `27`
- `execution_error`: `2`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error
- `execution_error`:
  - pg_017: psql:<stdin>:12: ERROR:  missing FROM-clause entry for table "k"
LINE 10:     k.name_kpi = 'preco_leite'
             ^
  - pg_020: psql:<stdin>:6: ERROR:  missing FROM-clause entry for table "k"
LINE 4: WHERE k.name_kpi = 'Ingestão'
              ^

### Suggested Interventions
- `wrong_result` (27): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `execution_error` (2): Investigar categoria e adicionar regra/few-shot especifico.

## Auto Taxonomy (2026-04-28 01:22:45Z)
- mode: `few-shot`
- total_tasks: `20`
- total_error_tasks: `13`
- execution_accuracy_pct: `35.0`

### Category Counts
- `wrong_result`: `12`
- `schema_grounding_error`: `1`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_004: ex=0 without execution error
  - pg_006: ex=0 without execution error
- `schema_grounding_error`:
  - pg_013: psql:<stdin>:12: ERROR:  column d.farm_id does not exist
LINE 6: JOIN public.farm f ON f.id = d.farm_id
                                     ^

### Suggested Interventions
- `wrong_result` (12): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `schema_grounding_error` (1): Aumentar grounding de schema e mapeamentos KPI; reforcar colunas permitidas.

## Auto Taxonomy (2026-04-28 01:24:09Z)
- mode: `few-shot`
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

## Runtime Event
- [2026-04-28 01:27:33Z] mode=`agent` task=`pg_012` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: psql:<stdin>:12: ERROR:  missing FROM-clause entry for table "m"
LINE 1: SELECT SUM(m.value) AS total_vaca_mastite
                   ^; repair_attempt_1: pergunta de maior entre grupos deve `

## Auto Taxonomy (2026-04-28 01:29:40Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `9`
- execution_accuracy_pct: `55.0`

### Category Counts
- `wrong_result`: `8`
- `missing_prediction`: `1`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_004: ex=0 without execution error
  - pg_006: ex=0 without execution error
- `missing_prediction`:
  - pg_012: missing prediction artifact

### Suggested Interventions
- `wrong_result` (8): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (1): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Auto Taxonomy (2026-04-28 02:07:48Z)
- mode: `zero-shot`
- total_tasks: `20`
- total_error_tasks: `15`
- execution_accuracy_pct: `25.0`

### Category Counts
- `wrong_result`: `13`
- `execution_error`: `2`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_006: ex=0 without execution error
  - pg_007: ex=0 without execution error
- `execution_error`:
  - pg_012: psql:<stdin>:9: ERROR:  missing FROM-clause entry for table "k"
LINE 7:     WHERE f.name = 'Parousia' AND k.name_kpi = 'vaca_mastite...
                                          ^
  - pg_020: psql:<stdin>:27: ERROR:  invalid input syntax for type numeric: "quality_score"
LINE 4:         meh.payload->>'quality_score'::numeric AS quality_sc...
                              ^

### Suggested Interventions
- `wrong_result` (13): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `execution_error` (2): Investigar categoria e adicionar regra/few-shot especifico.

## Auto Taxonomy (2026-04-28 02:09:00Z)
- mode: `few-shot`
- total_tasks: `20`
- total_error_tasks: `13`
- execution_accuracy_pct: `35.0`

### Category Counts
- `wrong_result`: `12`
- `schema_grounding_error`: `1`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_004: ex=0 without execution error
  - pg_006: ex=0 without execution error
- `schema_grounding_error`:
  - pg_013: psql:<stdin>:12: ERROR:  column d.farm_id does not exist
LINE 6: JOIN public.farm f ON f.id = d.farm_id
                                     ^

### Suggested Interventions
- `wrong_result` (12): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `schema_grounding_error` (1): Aumentar grounding de schema e mapeamentos KPI; reforcar colunas permitidas.

## Runtime Event
- [2026-04-28 02:12:19Z] mode=`agent` task=`pg_012` success=`False` category=`output_contract_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: pergunta escalar requer exatamente 1 linha e 1 coluna.; repair_attempt_1: pergunta de maior entre grupos deve finalizar em 1 linha (LIMIT 1 ou MAX).. Revise joins, nome`

## Auto Taxonomy (2026-04-28 02:14:40Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `10`
- execution_accuracy_pct: `50.0`

### Category Counts
- `wrong_result`: `9`
- `missing_prediction`: `1`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_004: ex=0 without execution error
  - pg_006: ex=0 without execution error
- `missing_prediction`:
  - pg_012: missing prediction artifact

### Suggested Interventions
- `wrong_result` (9): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (1): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Auto Taxonomy (2026-04-28 02:16:16Z)
- mode: `zero-shot`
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

## Auto Taxonomy (2026-04-28 02:17:51Z)
- mode: `few-shot`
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

## Auto Taxonomy (2026-04-28 02:26:47Z)
- mode: `zero-shot`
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

## Auto Taxonomy (2026-04-28 02:28:13Z)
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

## Auto Taxonomy (2026-04-28 02:31:01Z)
- mode: `zero-shot`
- total_tasks: `30`
- total_error_tasks: `23`
- execution_accuracy_pct: `23.33`

### Category Counts
- `wrong_result`: `23`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_004: ex=0 without execution error
  - pg_006: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (23): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-04-28 02:32:27Z)
- mode: `few-shot`
- total_tasks: `30`
- total_error_tasks: `8`
- execution_accuracy_pct: `73.33`

### Category Counts
- `wrong_result`: `8`

### Task Examples
- `wrong_result`:
  - pg_015: ex=0 without execution error
  - pg_016: ex=0 without execution error
  - pg_017: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (8): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Runtime Event
- [2026-04-28 10:23:12Z] mode=`agent` task=`pg_012` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: psql:<stdin>:12: ERROR:  missing FROM-clause entry for table "m"
LINE 1: SELECT SUM(m.value) AS total_vaca_mastite
                   ^; repair_attempt_1: pergunta de maior entre grupos deve `

## Auto Taxonomy (2026-04-28 10:25:31Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `10`
- execution_accuracy_pct: `50.0`

### Category Counts
- `wrong_result`: `9`
- `missing_prediction`: `1`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_004: ex=0 without execution error
  - pg_006: ex=0 without execution error
- `missing_prediction`:
  - pg_012: missing prediction artifact

### Suggested Interventions
- `wrong_result` (9): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (1): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Runtime Event
- [2026-04-29 02:15:30Z] mode=`agent` task=`pg_012` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: psql:<stdin>:12: ERROR:  missing FROM-clause entry for table "m"
LINE 1: SELECT SUM(m.value) AS total_vaca_mastite
                   ^; repair_attempt_1: pergunta de maior entre grupos deve `

## Auto Taxonomy (2026-04-29 02:17:57Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `20`
- execution_accuracy_pct: `0.0`

### Category Counts
- `wrong_result`: `19`
- `missing_prediction`: `1`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error
- `missing_prediction`:
  - pg_012: missing prediction artifact

### Suggested Interventions
- `wrong_result` (19): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (1): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Auto Taxonomy (2026-04-29 02:20:33Z)
- mode: `zero-shot`
- total_tasks: `20`
- total_error_tasks: `15`
- execution_accuracy_pct: `25.0`

### Category Counts
- `wrong_result`: `13`
- `execution_error`: `2`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_006: ex=0 without execution error
  - pg_007: ex=0 without execution error
- `execution_error`:
  - pg_012: psql:<stdin>:9: ERROR:  missing FROM-clause entry for table "k"
LINE 7:     WHERE f.name = 'Parousia' AND k.name_kpi = 'vaca_mastite...
                                          ^
  - pg_020: psql:<stdin>:28: ERROR:  invalid input syntax for type numeric: "quality_score"
LINE 4:         meh.payload->>'quality_score'::numeric AS quality_sc...
                              ^

### Suggested Interventions
- `wrong_result` (13): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `execution_error` (2): Investigar categoria e adicionar regra/few-shot especifico.

## Auto Taxonomy (2026-04-29 02:21:37Z)
- mode: `few-shot`
- total_tasks: `20`
- total_error_tasks: `12`
- execution_accuracy_pct: `40.0`

### Category Counts
- `wrong_result`: `11`
- `schema_grounding_error`: `1`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_004: ex=0 without execution error
  - pg_008: ex=0 without execution error
- `schema_grounding_error`:
  - pg_013: psql:<stdin>:12: ERROR:  column d.farm_id does not exist
LINE 6: JOIN public.farm f ON f.id = d.farm_id
                                     ^

### Suggested Interventions
- `wrong_result` (11): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `schema_grounding_error` (1): Aumentar grounding de schema e mapeamentos KPI; reforcar colunas permitidas.

## Runtime Event
- [2026-04-29 02:25:11Z] mode=`agent` task=`pg_012` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: psql:<stdin>:12: ERROR:  missing FROM-clause entry for table "m"
LINE 1: SELECT SUM(m.value) AS total_vaca_mastite
                   ^; repair_attempt_1: pergunta de maior entre grupos deve `

## Auto Taxonomy (2026-04-29 02:27:30Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `9`
- execution_accuracy_pct: `55.0`

### Category Counts
- `wrong_result`: `8`
- `missing_prediction`: `1`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_004: ex=0 without execution error
  - pg_006: ex=0 without execution error
- `missing_prediction`:
  - pg_012: missing prediction artifact

### Suggested Interventions
- `wrong_result` (8): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (1): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Runtime Event
- [2026-04-29 02:32:40Z] mode=`agent` task=`pg_012` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: psql:<stdin>:12: ERROR:  missing FROM-clause entry for table "m"
LINE 1: SELECT SUM(m.value) AS total_vaca_mastite
                   ^; repair_attempt_1: pergunta de maior entre grupos deve `

## Auto Taxonomy (2026-04-29 02:34:59Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `9`
- execution_accuracy_pct: `55.0`

### Category Counts
- `wrong_result`: `8`
- `missing_prediction`: `1`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_004: ex=0 without execution error
  - pg_006: ex=0 without execution error
- `missing_prediction`:
  - pg_012: missing prediction artifact

### Suggested Interventions
- `wrong_result` (8): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (1): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Runtime Event
- [2026-04-29 02:41:46Z] mode=`agent` task=`pg_012` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: psql:<stdin>:12: ERROR:  missing FROM-clause entry for table "m"
LINE 1: SELECT SUM(m.value) AS total_vaca_mastite
                   ^; repair_attempt_1: pergunta de maior entre grupos deve `

## Auto Taxonomy (2026-04-29 02:43:55Z)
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
  - pg_004: ex=0 without execution error
  - pg_009: ex=0 without execution error
- `missing_prediction`:
  - pg_012: missing prediction artifact

### Suggested Interventions
- `wrong_result` (6): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (1): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Runtime Event
- [2026-04-29 02:48:05Z] mode=`agent` task=`pg_004` success=`False` category=`generation_failure` validated=`False` retry_count=`3` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 3 tentativas.`

## Runtime Event
- [2026-04-29 02:50:25Z] mode=`agent` task=`pg_011` success=`False` category=`generation_failure` validated=`False` retry_count=`3` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 3 tentativas.`

## Runtime Event
- [2026-04-29 02:51:01Z] mode=`agent` task=`pg_012` success=`False` category=`output_contract_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: recencia por grupo requer ao menos 3 colunas (grupo,data,valor).; repair_attempt_1: pergunta de maior entre grupos deve finalizar em 1 linha (LIMIT 1 ou MAX).. Revise j`

## Runtime Event
- [2026-04-29 02:51:31Z] mode=`agent` task=`pg_013` success=`False` category=`generation_failure` validated=`False` retry_count=`3` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 3 tentativas.`

## Runtime Event
- [2026-04-29 02:51:55Z] mode=`agent` task=`pg_014` success=`False` category=`generation_failure` validated=`False` retry_count=`3` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 3 tentativas.`

## Runtime Event
- [2026-04-29 02:52:47Z] mode=`agent` task=`pg_017` success=`False` category=`generation_failure` validated=`False` retry_count=`3` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 3 tentativas.`

## Runtime Event
- [2026-04-29 02:53:48Z] mode=`agent` task=`pg_020` success=`False` category=`generation_failure` validated=`False` retry_count=`3` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 3 tentativas.`

## Auto Taxonomy (2026-04-29 02:53:50Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `10`
- execution_accuracy_pct: `50.0`

### Category Counts
- `missing_prediction`: `7`
- `wrong_result`: `3`

### Task Examples
- `missing_prediction`:
  - pg_004: missing prediction artifact
  - pg_011: missing prediction artifact
  - pg_012: missing prediction artifact
- `wrong_result`:
  - pg_007: ex=0 without execution error
  - pg_008: ex=0 without execution error
  - pg_019: ex=0 without execution error

### Suggested Interventions
- `missing_prediction` (7): Garantir isolamento por output-dir para evitar mistura de artefatos.
- `wrong_result` (3): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Runtime Event
- [2026-04-29 02:59:40Z] mode=`agent` task=`pg_012` success=`False` category=`output_contract_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: recencia por grupo requer ao menos 3 colunas (grupo,data,valor).; repair_attempt_1: pergunta de maior entre grupos deve finalizar em 1 linha (LIMIT 1 ou MAX).. Revise j`

## Runtime Event
- [2026-04-29 03:01:26Z] mode=`agent` task=`pg_015` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: psql:<stdin>:17: ERROR:  missing FROM-clause entry for table "diferenca_producao"
LINE 4:     SUM(diferenca_producao.value) AS total_producao
                ^; repair_attempt_1: psql:<stdin>`

## Auto Taxonomy (2026-04-29 03:02:35Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `9`
- execution_accuracy_pct: `55.0`

### Category Counts
- `wrong_result`: `7`
- `missing_prediction`: `2`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_004: ex=0 without execution error
  - pg_006: ex=0 without execution error
- `missing_prediction`:
  - pg_012: missing prediction artifact
  - pg_015: missing prediction artifact

### Suggested Interventions
- `wrong_result` (7): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (2): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Auto Taxonomy (2026-04-29 03:09:36Z)
- mode: `zero-shot`
- total_tasks: `20`
- total_error_tasks: `15`
- execution_accuracy_pct: `25.0`

### Category Counts
- `wrong_result`: `12`
- `execution_error`: `3`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_006: ex=0 without execution error
  - pg_007: ex=0 without execution error
- `execution_error`:
  - pg_008: psql:<stdin>:17: ERROR:  invalid input syntax for type integer: "D"
LINE 14:     AND m.lote_id = 'D'
                             ^
  - pg_012: psql:<stdin>:9: ERROR:  missing FROM-clause entry for table "k"
LINE 7:     WHERE f.name = 'Parousia' AND k.name_kpi = 'vaca_mastite...
                                          ^
  - pg_020: psql:<stdin>:28: ERROR:  invalid input syntax for type numeric: "quality_score"
LINE 4:         meh.payload->>'quality_score'::numeric AS quality_sc...
                              ^

### Suggested Interventions
- `wrong_result` (12): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `execution_error` (3): Investigar categoria e adicionar regra/few-shot especifico.

## Auto Taxonomy (2026-04-29 03:10:39Z)
- mode: `few-shot`
- total_tasks: `20`
- total_error_tasks: `12`
- execution_accuracy_pct: `40.0`

### Category Counts
- `wrong_result`: `11`
- `schema_grounding_error`: `1`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_004: ex=0 without execution error
  - pg_008: ex=0 without execution error
- `schema_grounding_error`:
  - pg_013: psql:<stdin>:12: ERROR:  column d.farm_id does not exist
LINE 6: JOIN public.farm f ON f.id = d.farm_id
                                     ^

### Suggested Interventions
- `wrong_result` (11): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `schema_grounding_error` (1): Aumentar grounding de schema e mapeamentos KPI; reforcar colunas permitidas.

## Runtime Event
- [2026-04-29 03:13:47Z] mode=`agent` task=`pg_012` success=`False` category=`output_contract_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: pergunta escalar requer exatamente 1 linha e 1 coluna.; repair_attempt_1: pergunta de maior entre grupos deve finalizar em 1 linha (LIMIT 1 ou MAX).. Revise joins, nome`

## Runtime Event
- [2026-04-29 03:15:31Z] mode=`agent` task=`pg_015` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: psql:<stdin>:18: ERROR:  missing FROM-clause entry for table "diferenca_producao"
LINE 4:     SUM(diferenca_producao.value) AS total_producao
                ^; repair_attempt_1: psql:<stdin>`

## Auto Taxonomy (2026-04-29 03:16:51Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `9`
- execution_accuracy_pct: `55.0`

### Category Counts
- `wrong_result`: `7`
- `missing_prediction`: `2`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_004: ex=0 without execution error
  - pg_006: ex=0 without execution error
- `missing_prediction`:
  - pg_012: missing prediction artifact
  - pg_015: missing prediction artifact

### Suggested Interventions
- `wrong_result` (7): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (2): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Auto Taxonomy (2026-04-29 11:18:34Z)
- mode: `zero-shot`
- total_tasks: `20`
- total_error_tasks: `15`
- execution_accuracy_pct: `25.0`

### Category Counts
- `wrong_result`: `12`
- `execution_error`: `3`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_006: ex=0 without execution error
  - pg_007: ex=0 without execution error
- `execution_error`:
  - pg_008: psql:<stdin>:16: ERROR:  invalid input syntax for type integer: "D"
LINE 14:     AND m.lote_id = 'D'
                             ^
  - pg_012: psql:<stdin>:9: ERROR:  missing FROM-clause entry for table "k"
LINE 7:     WHERE f.name = 'Parousia' AND k.name_kpi = 'vaca_mastite...
                                          ^
  - pg_020: psql:<stdin>:28: ERROR:  invalid input syntax for type numeric: "quality_score"
LINE 4:         meh.payload->>'quality_score'::numeric AS quality_sc...
                              ^

### Suggested Interventions
- `wrong_result` (12): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `execution_error` (3): Investigar categoria e adicionar regra/few-shot especifico.

## Auto Taxonomy (2026-04-29 11:19:33Z)
- mode: `few-shot`
- total_tasks: `20`
- total_error_tasks: `12`
- execution_accuracy_pct: `40.0`

### Category Counts
- `wrong_result`: `11`
- `schema_grounding_error`: `1`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_004: ex=0 without execution error
  - pg_008: ex=0 without execution error
- `schema_grounding_error`:
  - pg_013: psql:<stdin>:12: ERROR:  column d.farm_id does not exist
LINE 6: JOIN public.farm f ON f.id = d.farm_id
                                     ^

### Suggested Interventions
- `wrong_result` (11): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `schema_grounding_error` (1): Aumentar grounding de schema e mapeamentos KPI; reforcar colunas permitidas.

## Runtime Event
- [2026-04-29 11:23:00Z] mode=`agent` task=`pg_012` success=`False` category=`schema_grounding_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: psql:<stdin>:14: ERROR:  column recent_measure.value does not exist
LINE 1: SELECT SUM(recent_measure.value) AS total_vaca_mastite
                   ^
HINT:  Perhaps you meant to reference t`

## Runtime Event
- [2026-04-29 11:25:12Z] mode=`agent` task=`pg_015` success=`False` category=`execution_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: psql:<stdin>:17: ERROR:  missing FROM-clause entry for table "diferenca_producao"
LINE 4:     SUM(diferenca_producao.value) AS total_producao
                ^; repair_attempt_1: psql:<stdin>`

## Auto Taxonomy (2026-04-29 11:26:25Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `10`
- execution_accuracy_pct: `50.0`

### Category Counts
- `wrong_result`: `8`
- `missing_prediction`: `2`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_004: ex=0 without execution error
  - pg_006: ex=0 without execution error
- `missing_prediction`:
  - pg_012: missing prediction artifact
  - pg_015: missing prediction artifact

### Suggested Interventions
- `wrong_result` (8): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (2): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Runtime Event
- [2026-04-29 11:34:39Z] mode=`agent` task=`pg_012` success=`False` category=`output_contract_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: pergunta escalar requer exatamente 1 linha e 1 coluna.; repair_attempt_1: pergunta de maior entre grupos deve finalizar em 1 linha (LIMIT 1 ou MAX).. Revise joins, nome`

## Auto Taxonomy (2026-04-29 11:37:21Z)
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
  - pg_004: ex=0 without execution error
  - pg_009: ex=0 without execution error
- `missing_prediction`:
  - pg_012: missing prediction artifact

### Suggested Interventions
- `wrong_result` (6): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (1): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Runtime Event
- [2026-04-29 11:50:45Z] mode=`agent` task=`pg_012` success=`False` category=`output_contract_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: pergunta escalar requer exatamente 1 linha e 1 coluna.; repair_attempt_1: pergunta de maior entre grupos deve finalizar em 1 linha (LIMIT 1 ou MAX).. Revise joins, nome`

## Runtime Event
- [2026-04-29 11:52:54Z] mode=`agent` task=`pg_015` success=`False` category=`execution_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: psql:<stdin>:17: ERROR:  missing FROM-clause entry for table "diferenca_producao"
LINE 4:     SUM(diferenca_producao.value) AS total_producao
                ^; repair_attempt_1: psql:<stdin>`

## Auto Taxonomy (2026-04-29 11:53:56Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `10`
- execution_accuracy_pct: `55.0`

### Category Counts
- `wrong_result`: `8`
- `missing_prediction`: `1`
- `execution_error`: `1`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_004: ex=0 without execution error
  - pg_006: ex=0 without execution error
- `missing_prediction`:
  - pg_012: missing prediction artifact
- `execution_error`:
  - pg_015: Falha de execução SQL. Último erro: candidate_1: psql:<stdin>:17: ERROR:  missing FROM-clause entry for table "diferenca_producao"
LINE 4:     SUM(diferenca_producao.value) AS total_producao
                ^; repair_att

### Suggested Interventions
- `wrong_result` (8): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (1): Garantir isolamento por output-dir para evitar mistura de artefatos.
- `execution_error` (1): Investigar categoria e adicionar regra/few-shot especifico.

## Runtime Event
- [2026-04-29 11:55:26Z] mode=`agent` task=`pg_012` success=`False` category=`output_contract_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: recencia por grupo requer ao menos 3 colunas (grupo,data,valor).; repair_attempt_1: pergunta de maior entre grupos deve finalizar em 1 linha (LIMIT 1 ou MAX).. Revise j`

## Runtime Event
- [2026-04-29 11:57:32Z] mode=`agent` task=`pg_015` success=`False` category=`execution_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: psql:<stdin>:18: ERROR:  missing FROM-clause entry for table "diferenca_producao"
LINE 4:     SUM(diferenca_producao.value) AS total_producao
                ^; repair_attempt_1: psql:<stdin>`

## Runtime Event
- [2026-04-29 11:58:00Z] mode=`agent` task=`pg_012` success=`False` category=`output_contract_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: recencia por grupo requer ao menos 3 colunas (grupo,data,valor).; repair_attempt_1: pergunta de maior entre grupos deve finalizar em 1 linha (LIMIT 1 ou MAX).. Revise j`

## Auto Taxonomy (2026-04-29 11:59:08Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `12`
- execution_accuracy_pct: `40.0`

### Category Counts
- `wrong_result`: `10`
- `missing_prediction`: `2`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_004: ex=0 without execution error
  - pg_006: ex=0 without execution error
- `missing_prediction`:
  - pg_012: missing prediction artifact
  - pg_015: missing prediction artifact

### Suggested Interventions
- `wrong_result` (10): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (2): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Auto Taxonomy (2026-04-29 11:59:17Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `20`
- execution_accuracy_pct: `0.0`

### Category Counts
- `execution_error`: `18`
- `missing_prediction`: `2`

### Task Examples
- `execution_error`:
  - pg_001: permission denied while trying to connect to the docker API at unix:///var/run/docker.sock
  - pg_002: permission denied while trying to connect to the docker API at unix:///var/run/docker.sock
  - pg_003: permission denied while trying to connect to the docker API at unix:///var/run/docker.sock
- `missing_prediction`:
  - pg_012: missing prediction artifact
  - pg_015: missing prediction artifact

### Suggested Interventions
- `execution_error` (18): Investigar categoria e adicionar regra/few-shot especifico.
- `missing_prediction` (2): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Runtime Event
- [2026-04-29 11:59:28Z] mode=`agent` task=`pg_015` success=`False` category=`execution_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: psql:<stdin>:18: ERROR:  missing FROM-clause entry for table "diferenca_producao"
LINE 4:     SUM(diferenca_producao.value) AS total_producao
                ^; repair_attempt_1: psql:<stdin>`

## Auto Taxonomy (2026-04-29 11:59:30Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `12`
- execution_accuracy_pct: `40.0`

### Category Counts
- `wrong_result`: `10`
- `missing_prediction`: `2`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_004: ex=0 without execution error
  - pg_006: ex=0 without execution error
- `missing_prediction`:
  - pg_012: missing prediction artifact
  - pg_015: missing prediction artifact

### Suggested Interventions
- `wrong_result` (10): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (2): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Runtime Event
- [2026-04-29 12:09:52Z] mode=`agent` task=`pg_015` success=`False` category=`schema_grounding_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: psql:<stdin>:17: ERROR:  relation "filtered_measure.measure" does not exist
LINE 5:   FROM filtered_measure.measure m
               ^; repair_attempt_1: psql:<stdin>:17: ERROR:  missing FROM`

## Auto Taxonomy (2026-04-29 12:11:04Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `9`
- execution_accuracy_pct: `55.0`

### Category Counts
- `wrong_result`: `8`
- `missing_prediction`: `1`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_004: ex=0 without execution error
  - pg_009: ex=0 without execution error
- `missing_prediction`:
  - pg_015: missing prediction artifact

### Suggested Interventions
- `wrong_result` (8): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (1): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Runtime Event
- [2026-04-29 13:15:03Z] mode=`agent` task=`pg_015` success=`False` category=`schema_grounding_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: psql:<stdin>:17: ERROR:  relation "producao_lotes.farm" does not exist
LINE 6:   JOIN producao_lotes.farm f ON f.id = m.farm_id
               ^; repair_attempt_1: psql:<stdin>:17: ERROR:  mi`

## Auto Taxonomy (2026-04-29 13:16:04Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `10`
- execution_accuracy_pct: `50.0`

### Category Counts
- `wrong_result`: `9`
- `missing_prediction`: `1`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_004: ex=0 without execution error
  - pg_006: ex=0 without execution error
- `missing_prediction`:
  - pg_015: missing prediction artifact

### Suggested Interventions
- `wrong_result` (9): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (1): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Runtime Event
- [2026-04-29 13:21:43Z] mode=`agent` task=`pg_015` success=`False` category=`execution_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: psql:<stdin>:18: ERROR:  missing FROM-clause entry for table "producao_lotes"
LINE 4:     SUM(producao_lotes.value) AS total_producao
                ^; repair_attempt_1: psql:<stdin>:18: ERR`

## Auto Taxonomy (2026-04-29 13:22:43Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `10`
- execution_accuracy_pct: `50.0`

### Category Counts
- `wrong_result`: `9`
- `missing_prediction`: `1`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_004: ex=0 without execution error
  - pg_006: ex=0 without execution error
- `missing_prediction`:
  - pg_015: missing prediction artifact

### Suggested Interventions
- `wrong_result` (9): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (1): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Runtime Event
- [2026-04-29 13:29:34Z] mode=`agent` task=`pg_004` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-04-29 13:31:46Z] mode=`agent` task=`pg_011` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-04-29 13:32:48Z] mode=`agent` task=`pg_013` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-04-29 13:33:23Z] mode=`agent` task=`pg_014` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-04-29 13:34:55Z] mode=`agent` task=`pg_015` success=`False` category=`execution_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: psql:<stdin>:18: ERROR:  missing FROM-clause entry for table "producao_lotes"
LINE 4:     SUM(producao_lotes.value) AS total_producao
                ^; repair_attempt_1: psql:<stdin>:18: ERR`

## Runtime Event
- [2026-04-29 13:35:39Z] mode=`agent` task=`pg_017` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Auto Taxonomy (2026-04-29 13:36:45Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `11`
- execution_accuracy_pct: `45.0`

### Category Counts
- `missing_prediction`: `6`
- `wrong_result`: `5`

### Task Examples
- `missing_prediction`:
  - pg_004: missing prediction artifact
  - pg_011: missing prediction artifact
  - pg_013: missing prediction artifact
- `wrong_result`:
  - pg_006: ex=0 without execution error
  - pg_007: ex=0 without execution error
  - pg_012: ex=0 without execution error

### Suggested Interventions
- `missing_prediction` (6): Garantir isolamento por output-dir para evitar mistura de artefatos.
- `wrong_result` (5): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Runtime Event
- [2026-04-29 13:39:57Z] mode=`agent` task=`pg_004` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-04-29 13:42:14Z] mode=`agent` task=`pg_011` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-04-29 13:43:16Z] mode=`agent` task=`pg_013` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-04-29 13:43:51Z] mode=`agent` task=`pg_014` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-04-29 13:44:54Z] mode=`agent` task=`pg_017` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Auto Taxonomy (2026-04-29 13:46:00Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `10`
- execution_accuracy_pct: `50.0`

### Category Counts
- `missing_prediction`: `5`
- `wrong_result`: `5`

### Task Examples
- `missing_prediction`:
  - pg_004: missing prediction artifact
  - pg_011: missing prediction artifact
  - pg_013: missing prediction artifact
- `wrong_result`:
  - pg_006: ex=0 without execution error
  - pg_007: ex=0 without execution error
  - pg_012: ex=0 without execution error

### Suggested Interventions
- `missing_prediction` (5): Garantir isolamento por output-dir para evitar mistura de artefatos.
- `wrong_result` (5): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Runtime Event
- [2026-04-29 13:51:04Z] mode=`agent` task=`pg_013` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-04-29 13:51:39Z] mode=`agent` task=`pg_014` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-04-29 13:52:43Z] mode=`agent` task=`pg_017` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Auto Taxonomy (2026-04-29 13:53:49Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `8`
- execution_accuracy_pct: `60.0`

### Category Counts
- `wrong_result`: `5`
- `missing_prediction`: `3`

### Task Examples
- `wrong_result`:
  - pg_006: ex=0 without execution error
  - pg_007: ex=0 without execution error
  - pg_012: ex=0 without execution error
- `missing_prediction`:
  - pg_013: missing prediction artifact
  - pg_014: missing prediction artifact
  - pg_017: missing prediction artifact

### Suggested Interventions
- `wrong_result` (5): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (3): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Runtime Event
- [2026-04-29 14:05:28Z] mode=`agent` task=`pg_012` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-04-29 14:06:21Z] mode=`agent` task=`pg_014` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-04-29 14:07:26Z] mode=`agent` task=`pg_017` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-04-29 14:09:00Z] mode=`agent` task=`pg_020` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Auto Taxonomy (2026-04-29 14:09:02Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `7`
- execution_accuracy_pct: `65.0`

### Category Counts
- `missing_prediction`: `4`
- `wrong_result`: `3`

### Task Examples
- `missing_prediction`:
  - pg_012: missing prediction artifact
  - pg_014: missing prediction artifact
  - pg_017: missing prediction artifact
- `wrong_result`:
  - pg_006: ex=0 without execution error
  - pg_007: ex=0 without execution error
  - pg_019: ex=0 without execution error

### Suggested Interventions
- `missing_prediction` (4): Garantir isolamento por output-dir para evitar mistura de artefatos.
- `wrong_result` (3): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Runtime Event
- [2026-04-29 14:16:43Z] mode=`agent` task=`pg_017` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Auto Taxonomy (2026-04-29 14:17:53Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `6`
- execution_accuracy_pct: `70.0`

### Category Counts
- `wrong_result`: `5`
- `missing_prediction`: `1`

### Task Examples
- `wrong_result`:
  - pg_006: ex=0 without execution error
  - pg_007: ex=0 without execution error
  - pg_014: ex=0 without execution error
- `missing_prediction`:
  - pg_017: missing prediction artifact

### Suggested Interventions
- `wrong_result` (5): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (1): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Runtime Event
- [2026-04-29 17:25:19Z] mode=`agent` task=`pg_024` success=`False` category=`output_contract_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: pergunta de resposta única requer exatamente 1 linha.; candidate_2: contrato de resultado: pergunta de resposta única requer exatamente 1 linha.. Revise joins, nomes de`

## Runtime Event
- [2026-04-29 17:26:22Z] mode=`agent` task=`pg_024` success=`False` category=`output_contract_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: pergunta de resposta única requer exatamente 1 linha.; candidate_2: contrato de resultado: pergunta de resposta única requer exatamente 1 linha.. Revise joins, nomes de`

## Runtime Event
- [2026-04-29 17:26:54Z] mode=`agent` task=`pg_025` success=`False` category=`output_contract_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: recencia singular requer exatamente 1 linha.; candidate_2: contrato de resultado: recencia singular requer exatamente 1 linha.. Revise joins, nomes de coluna e filtros.`

## Runtime Event
- [2026-04-29 17:27:04Z] mode=`agent` task=`pg_024` success=`False` category=`output_contract_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: pergunta de resposta única requer exatamente 1 linha.; candidate_2: contrato de resultado: pergunta de resposta única requer exatamente 1 linha.. Revise joins, nomes de`

## Runtime Event
- [2026-04-29 17:27:04Z] mode=`agent` task=`pg_024` success=`False` category=`output_contract_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: pergunta de resposta única requer exatamente 1 linha.; candidate_2: contrato de resultado: pergunta de resposta única requer exatamente 1 linha.. Revise joins, nomes de`

## Runtime Event
- [2026-04-29 17:28:22Z] mode=`agent` task=`pg_025` success=`False` category=`output_contract_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: recencia singular requer exatamente 1 linha.; candidate_2: contrato de resultado: recencia singular requer exatamente 1 linha.. Revise joins, nomes de coluna e filtros.`

## Runtime Event
- [2026-04-29 17:29:14Z] mode=`agent` task=`pg_025` success=`False` category=`output_contract_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: recencia singular requer exatamente 1 linha.; candidate_2: contrato de resultado: recencia singular requer exatamente 1 linha.. Revise joins, nomes de coluna e filtros.`

## Runtime Event
- [2026-04-29 17:29:39Z] mode=`agent` task=`pg_025` success=`False` category=`output_contract_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: recencia singular requer exatamente 1 linha.; repair_attempt_1: pergunta de recencia singular deve retornar apenas metrica e data. Revise joins, nomes de coluna e filtr`

## Runtime Event
- [2026-04-29 17:29:43Z] mode=`agent` task=`pg_026` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-04-29 17:29:52Z] mode=`agent` task=`pg_027` success=`False` category=`output_contract_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: top-N de valores requer colunas de contexto (ex.: lote,data,valor).; repair_attempt_1: top-5 requer LIMIT ou filtro por ranking. Revise joins, nomes de coluna e filtros`

## Runtime Event
- [2026-04-29 17:30:27Z] mode=`agent` task=`pg_027` success=`False` category=`output_contract_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: top-N de valores requer colunas de contexto (ex.: lote,data,valor).; repair_attempt_1: alias/tabela não definida para referência: l.name. Revise joins, nomes de coluna `

## Runtime Event
- [2026-04-29 17:31:07Z] mode=`agent` task=`pg_027` success=`False` category=`output_contract_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: top-N de valores requer colunas de contexto (ex.: lote,data,valor).; repair_attempt_1: alias/tabela não definida para referência: l.name. Revise joins, nomes de coluna `

## Runtime Event
- [2026-04-29 17:31:18Z] mode=`agent` task=`pg_028` success=`False` category=`output_contract_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: top-N de valores requer colunas de contexto (ex.: lote,data,valor).; repair_attempt_1: top-5 requer LIMIT ou filtro por ranking. Revise joins, nomes de coluna e filtros`

## Runtime Event
- [2026-04-29 17:31:25Z] mode=`agent` task=`pg_027` success=`False` category=`output_contract_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: top-N de valores requer colunas de contexto (ex.: lote,data,valor).; repair_attempt_1: top-5 requer LIMIT ou filtro por ranking. Revise joins, nomes de coluna e filtros`

## Runtime Event
- [2026-04-29 17:31:42Z] mode=`agent` task=`pg_028` success=`False` category=`output_contract_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: top-N de valores requer colunas de contexto (ex.: lote,data,valor).; repair_attempt_1: top-5 requer LIMIT ou filtro por ranking. Revise joins, nomes de coluna e filtros`

## Runtime Event
- [2026-04-29 17:32:23Z] mode=`agent` task=`pg_028` success=`False` category=`output_contract_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: top-N de valores requer colunas de contexto (ex.: lote,data,valor).; repair_attempt_1: top-5 requer LIMIT ou filtro por ranking. Revise joins, nomes de coluna e filtros`

## Runtime Event
- [2026-04-29 17:32:43Z] mode=`agent` task=`pg_028` success=`False` category=`output_contract_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: top-N de valores requer colunas de contexto (ex.: lote,data,valor).; repair_attempt_1: top-5 requer LIMIT ou filtro por ranking. Revise joins, nomes de coluna e filtros`

## Runtime Event
- [2026-04-29 17:33:03Z] mode=`agent` task=`pg_028` success=`False` category=`output_contract_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: top-N de valores requer colunas de contexto (ex.: lote,data,valor).; repair_attempt_1: top-5 requer LIMIT ou filtro por ranking. Revise joins, nomes de coluna e filtros`

## Auto Taxonomy (2026-04-29 17:38:16Z)
- mode: `agent`
- total_tasks: `30`
- total_error_tasks: `30`
- execution_accuracy_pct: `0.0`

### Category Counts
- `wrong_result`: `26`
- `output_contract_error`: `2`
- `missing_prediction`: `2`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error
- `output_contract_error`:
  - pg_024: Falha de execução SQL. Último erro: candidate_1: contrato de resultado: pergunta de resposta única requer exatamente 1 linha.; candidate_2: contrato de resultado: pergunta de resposta única requer exatamente 1 linha.. Re
  - pg_025: Falha de execução SQL. Último erro: candidate_1: contrato de resultado: recencia singular requer exatamente 1 linha.; repair_attempt_1: pergunta de recencia singular deve retornar apenas metrica e data. Revise joins, nom
- `missing_prediction`:
  - pg_027: missing prediction artifact
  - pg_028: missing prediction artifact

### Suggested Interventions
- `wrong_result` (26): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `output_contract_error` (2): Reforcar prompt/few-shot de shape/ordem/alias; validar contrato antes de aceitar SQL.
- `missing_prediction` (2): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Auto Taxonomy (2026-04-29 17:38:54Z)
- mode: `agent`
- total_tasks: `30`
- total_error_tasks: `30`
- execution_accuracy_pct: `0.0`

### Category Counts
- `wrong_result`: `26`
- `output_contract_error`: `2`
- `missing_prediction`: `2`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error
- `output_contract_error`:
  - pg_024: Falha de execução SQL. Último erro: candidate_1: contrato de resultado: pergunta de resposta única requer exatamente 1 linha.; candidate_2: contrato de resultado: pergunta de resposta única requer exatamente 1 linha.. Re
  - pg_025: Falha de execução SQL. Último erro: candidate_1: contrato de resultado: recencia singular requer exatamente 1 linha.; repair_attempt_1: pergunta de recencia singular deve retornar apenas metrica e data. Revise joins, nom
- `missing_prediction`:
  - pg_027: missing prediction artifact
  - pg_028: missing prediction artifact

### Suggested Interventions
- `wrong_result` (26): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `output_contract_error` (2): Reforcar prompt/few-shot de shape/ordem/alias; validar contrato antes de aceitar SQL.
- `missing_prediction` (2): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Auto Taxonomy (2026-04-29 17:38:56Z)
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

## Auto Taxonomy (2026-04-29 17:39:19Z)
- mode: `agent`
- total_tasks: `30`
- total_error_tasks: `30`
- execution_accuracy_pct: `0.0`

### Category Counts
- `wrong_result`: `26`
- `output_contract_error`: `2`
- `missing_prediction`: `2`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error
- `output_contract_error`:
  - pg_024: Falha de execução SQL. Último erro: candidate_1: contrato de resultado: pergunta de resposta única requer exatamente 1 linha.; candidate_2: contrato de resultado: pergunta de resposta única requer exatamente 1 linha.. Re
  - pg_025: Falha de execução SQL. Último erro: candidate_1: contrato de resultado: recencia singular requer exatamente 1 linha.; repair_attempt_1: pergunta de recencia singular deve retornar apenas metrica e data. Revise joins, nom
- `missing_prediction`:
  - pg_027: missing prediction artifact
  - pg_028: missing prediction artifact

### Suggested Interventions
- `wrong_result` (26): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `output_contract_error` (2): Reforcar prompt/few-shot de shape/ordem/alias; validar contrato antes de aceitar SQL.
- `missing_prediction` (2): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Auto Taxonomy (2026-04-29 18:06:58Z)
- mode: `zero-shot`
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

## Auto Taxonomy (2026-04-29 18:08:18Z)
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
- [2026-04-29 19:37:52Z] mode=`agent` task=`pg_024` success=`False` category=`output_contract_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: pergunta de resposta única requer exatamente 1 linha.; candidate_2: contrato de resultado: pergunta de resposta única requer exatamente 1 linha.. Revise joins, nomes de`

## Runtime Event
- [2026-04-29 19:40:27Z] mode=`agent` task=`pg_027` success=`False` category=`output_contract_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: top-N de valores requer colunas de contexto (ex.: lote,data,valor).; repair_attempt_1: top-5 requer LIMIT ou filtro por ranking. Revise joins, nomes de coluna e filtros`

## Runtime Event
- [2026-04-29 19:41:22Z] mode=`agent` task=`pg_028` success=`False` category=`output_contract_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: top-N de valores requer colunas de contexto (ex.: lote,data,valor).; repair_attempt_1: top-5 requer LIMIT ou filtro por ranking. Revise joins, nomes de coluna e filtros`

## Auto Taxonomy (2026-04-29 19:43:41Z)
- mode: `agent`
- total_tasks: `30`
- total_error_tasks: `30`
- execution_accuracy_pct: `0.0`

### Category Counts
- `wrong_result`: `27`
- `missing_prediction`: `3`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error
- `missing_prediction`:
  - pg_024: missing prediction artifact
  - pg_027: missing prediction artifact
  - pg_028: missing prediction artifact

### Suggested Interventions
- `wrong_result` (27): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (3): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Auto Taxonomy (2026-04-29 21:27:38Z)
- mode: `zero-shot`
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

## Auto Taxonomy (2026-04-29 21:29:02Z)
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

## Auto Taxonomy (2026-04-29 22:02:26Z)
- mode: `zero-shot`
- total_tasks: `20`
- total_error_tasks: `15`
- execution_accuracy_pct: `25.0`

### Category Counts
- `wrong_result`: `13`
- `execution_error`: `2`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_006: ex=0 without execution error
  - pg_007: ex=0 without execution error
- `execution_error`:
  - pg_012: psql:<stdin>:9: ERROR:  missing FROM-clause entry for table "k"
LINE 7:     WHERE f.name = 'Parousia' AND k.name_kpi = 'vaca_mastite...
                                          ^
  - pg_020: psql:<stdin>:28: ERROR:  invalid input syntax for type numeric: "quality_score"
LINE 4:         meh.payload->>'quality_score'::numeric AS quality_sc...
                              ^

### Suggested Interventions
- `wrong_result` (13): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `execution_error` (2): Investigar categoria e adicionar regra/few-shot especifico.

## Auto Taxonomy (2026-04-29 22:03:27Z)
- mode: `few-shot`
- total_tasks: `20`
- total_error_tasks: `12`
- execution_accuracy_pct: `40.0`

### Category Counts
- `wrong_result`: `11`
- `schema_grounding_error`: `1`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_004: ex=0 without execution error
  - pg_008: ex=0 without execution error
- `schema_grounding_error`:
  - pg_013: psql:<stdin>:12: ERROR:  column d.farm_id does not exist
LINE 6: JOIN public.farm f ON f.id = d.farm_id
                                     ^

### Suggested Interventions
- `wrong_result` (11): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `schema_grounding_error` (1): Aumentar grounding de schema e mapeamentos KPI; reforcar colunas permitidas.

## Runtime Event
- [2026-04-29 22:07:52Z] mode=`agent` task=`pg_017` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Auto Taxonomy (2026-04-29 22:09:06Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `6`
- execution_accuracy_pct: `70.0`

### Category Counts
- `wrong_result`: `5`
- `missing_prediction`: `1`

### Task Examples
- `wrong_result`:
  - pg_006: ex=0 without execution error
  - pg_007: ex=0 without execution error
  - pg_014: ex=0 without execution error
- `missing_prediction`:
  - pg_017: missing prediction artifact

### Suggested Interventions
- `wrong_result` (5): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (1): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Auto Taxonomy (2026-04-30 18:53:11Z)
- mode: `zero-shot`
- total_tasks: `19`
- total_error_tasks: `15`
- execution_accuracy_pct: `21.05`

### Category Counts
- `wrong_result`: `13`
- `execution_error`: `2`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_005: ex=0 without execution error
  - pg_006: ex=0 without execution error
- `execution_error`:
  - pg_008: psql:<stdin>:16: ERROR:  invalid input syntax for type integer: "D"
LINE 14:     AND m.lote_id = 'D'
                             ^
  - pg_018: psql:<stdin>:29: ERROR:  column "l.id" must appear in the GROUP BY clause or be used in an aggregate function
LINE 19:     l.id AS lote,
             ^

### Suggested Interventions
- `wrong_result` (13): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `execution_error` (2): Investigar categoria e adicionar regra/few-shot especifico.

## Auto Taxonomy (2026-04-30 18:54:08Z)
- mode: `few-shot`
- total_tasks: `19`
- total_error_tasks: `13`
- execution_accuracy_pct: `31.58`

### Category Counts
- `wrong_result`: `12`
- `schema_grounding_error`: `1`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_004: ex=0 without execution error
  - pg_005: ex=0 without execution error
- `schema_grounding_error`:
  - pg_013: psql:<stdin>:12: ERROR:  column d.farm_id does not exist
LINE 6: JOIN public.farm f ON f.id = d.farm_id
                                     ^

### Suggested Interventions
- `wrong_result` (12): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `schema_grounding_error` (1): Aumentar grounding de schema e mapeamentos KPI; reforcar colunas permitidas.

## Auto Taxonomy (2026-04-30 19:05:27Z)
- mode: `agent`
- total_tasks: `19`
- total_error_tasks: `9`
- execution_accuracy_pct: `52.63`

### Category Counts
- `wrong_result`: `9`

### Task Examples
- `wrong_result`:
  - pg_005: ex=0 without execution error
  - pg_006: ex=0 without execution error
  - pg_007: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (9): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-05-01 10:41:11Z)
- mode: `zero-shot`
- total_tasks: `20`
- total_error_tasks: `17`
- execution_accuracy_pct: `15.0`

### Category Counts
- `wrong_result`: `15`
- `execution_error`: `2`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_005: ex=0 without execution error
  - pg_006: ex=0 without execution error
- `execution_error`:
  - pg_008: psql:<stdin>:11: ERROR:  missing FROM-clause entry for table "f"
LINE 9:     l.name = 'D' AND f.name = 'Parousia'
                             ^
  - pg_018: psql:<stdin>:29: ERROR:  column "l.id" must appear in the GROUP BY clause or be used in an aggregate function
LINE 19:     l.id AS lote,
             ^

### Suggested Interventions
- `wrong_result` (15): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `execution_error` (2): Investigar categoria e adicionar regra/few-shot especifico.

## Auto Taxonomy (2026-05-01 10:42:11Z)
- mode: `few-shot`
- total_tasks: `20`
- total_error_tasks: `13`
- execution_accuracy_pct: `35.0`

### Category Counts
- `wrong_result`: `12`
- `schema_grounding_error`: `1`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_004: ex=0 without execution error
  - pg_005: ex=0 without execution error
- `schema_grounding_error`:
  - pg_013: psql:<stdin>:12: ERROR:  column d.farm_id does not exist
LINE 6: JOIN public.farm f ON f.id = d.farm_id
                                     ^

### Suggested Interventions
- `wrong_result` (12): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `schema_grounding_error` (1): Aumentar grounding de schema e mapeamentos KPI; reforcar colunas permitidas.

## Auto Taxonomy (2026-05-01 10:57:08Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `12`
- execution_accuracy_pct: `40.0`

### Category Counts
- `wrong_result`: `12`

### Task Examples
- `wrong_result`:
  - pg_005: ex=0 without execution error
  - pg_006: ex=0 without execution error
  - pg_007: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (12): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-05-01 11:25:55Z)
- mode: `zero-shot`
- total_tasks: `20`
- total_error_tasks: `17`
- execution_accuracy_pct: `15.0`

### Category Counts
- `wrong_result`: `15`
- `execution_error`: `2`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_005: ex=0 without execution error
  - pg_006: ex=0 without execution error
- `execution_error`:
  - pg_008: psql:<stdin>:11: ERROR:  missing FROM-clause entry for table "f"
LINE 9:     l.name = 'D' AND f.name = 'Parousia'
                             ^
  - pg_018: psql:<stdin>:29: ERROR:  column "l.id" must appear in the GROUP BY clause or be used in an aggregate function
LINE 19:     l.id AS lote,
             ^

### Suggested Interventions
- `wrong_result` (15): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `execution_error` (2): Investigar categoria e adicionar regra/few-shot especifico.

## Auto Taxonomy (2026-05-01 11:26:55Z)
- mode: `few-shot`
- total_tasks: `20`
- total_error_tasks: `13`
- execution_accuracy_pct: `35.0`

### Category Counts
- `wrong_result`: `12`
- `schema_grounding_error`: `1`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_004: ex=0 without execution error
  - pg_005: ex=0 without execution error
- `schema_grounding_error`:
  - pg_013: psql:<stdin>:12: ERROR:  column d.farm_id does not exist
LINE 6: JOIN public.farm f ON f.id = d.farm_id
                                     ^

### Suggested Interventions
- `wrong_result` (12): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `schema_grounding_error` (1): Aumentar grounding de schema e mapeamentos KPI; reforcar colunas permitidas.

## Auto Taxonomy (2026-05-01 11:41:35Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `12`
- execution_accuracy_pct: `40.0`

### Category Counts
- `wrong_result`: `12`

### Task Examples
- `wrong_result`:
  - pg_005: ex=0 without execution error
  - pg_006: ex=0 without execution error
  - pg_007: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (12): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-05-01 11:50:07Z)
- mode: `zero-shot`
- total_tasks: `20`
- total_error_tasks: `17`
- execution_accuracy_pct: `15.0`

### Category Counts
- `wrong_result`: `15`
- `execution_error`: `2`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_005: ex=0 without execution error
  - pg_006: ex=0 without execution error
- `execution_error`:
  - pg_008: psql:<stdin>:11: ERROR:  missing FROM-clause entry for table "f"
LINE 9:     l.name = 'D' AND f.name = 'Parousia'
                             ^
  - pg_018: psql:<stdin>:29: ERROR:  column "l.id" must appear in the GROUP BY clause or be used in an aggregate function
LINE 19:     l.id AS lote,
             ^

### Suggested Interventions
- `wrong_result` (15): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `execution_error` (2): Investigar categoria e adicionar regra/few-shot especifico.

## Auto Taxonomy (2026-05-01 11:51:07Z)
- mode: `few-shot`
- total_tasks: `20`
- total_error_tasks: `13`
- execution_accuracy_pct: `35.0`

### Category Counts
- `wrong_result`: `12`
- `schema_grounding_error`: `1`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_004: ex=0 without execution error
  - pg_005: ex=0 without execution error
- `schema_grounding_error`:
  - pg_013: psql:<stdin>:12: ERROR:  column d.farm_id does not exist
LINE 6: JOIN public.farm f ON f.id = d.farm_id
                                     ^

### Suggested Interventions
- `wrong_result` (12): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `schema_grounding_error` (1): Aumentar grounding de schema e mapeamentos KPI; reforcar colunas permitidas.

## Runtime Event
- [2026-05-01 11:55:17Z] mode=`agent` task=`pg_009` success=`False` category=`execution_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: Resultado vazio (0 linhas).; repair_attempt_1: Resultado vazio (0 linhas).. Revise joins, nomes de coluna e filtros.`

## Runtime Event
- [2026-05-01 11:57:57Z] mode=`agent` task=`pg_012` success=`False` category=`execution_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: Resultado vazio (0 linhas).; candidate_2: Resultado vazio (linha sem conteúdo).. Revise joins, nomes de coluna e filtros.`

## Runtime Event
- [2026-05-01 12:01:23Z] mode=`agent` task=`pg_017` success=`False` category=`execution_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: Resultado vazio (linha sem conteúdo).; repair_attempt_1: Resultado vazio (linha sem conteúdo).. Revise joins, nomes de coluna e filtros.`

## Auto Taxonomy (2026-05-01 12:02:13Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `11`
- execution_accuracy_pct: `45.0`

### Category Counts
- `wrong_result`: `8`
- `missing_prediction`: `3`

### Task Examples
- `wrong_result`:
  - pg_005: ex=0 without execution error
  - pg_006: ex=0 without execution error
  - pg_008: ex=0 without execution error
- `missing_prediction`:
  - pg_009: missing prediction artifact
  - pg_012: missing prediction artifact
  - pg_017: missing prediction artifact

### Suggested Interventions
- `wrong_result` (8): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (3): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Runtime Event
- [2026-05-01 12:10:22Z] mode=`agent` task=`pg_005` success=`False` category=`execution_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: Resultado vazio (0 linhas).; candidate_2: Resultado vazio (0 linhas).. Revise joins, nomes de coluna e filtros.`

## Runtime Event
- [2026-05-01 12:11:26Z] mode=`agent` task=`pg_007` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-05-01 12:12:20Z] mode=`agent` task=`pg_009` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-05-01 12:14:05Z] mode=`agent` task=`pg_012` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-05-01 12:15:14Z] mode=`agent` task=`pg_014` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-05-01 12:17:01Z] mode=`agent` task=`pg_017` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-05-01 12:17:48Z] mode=`agent` task=`pg_018` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-05-01 12:18:47Z] mode=`agent` task=`pg_019` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Auto Taxonomy (2026-05-01 12:19:07Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `12`
- execution_accuracy_pct: `40.0`

### Category Counts
- `missing_prediction`: `8`
- `wrong_result`: `4`

### Task Examples
- `missing_prediction`:
  - pg_005: missing prediction artifact
  - pg_007: missing prediction artifact
  - pg_009: missing prediction artifact
- `wrong_result`:
  - pg_006: ex=0 without execution error
  - pg_008: ex=0 without execution error
  - pg_015: ex=0 without execution error

### Suggested Interventions
- `missing_prediction` (8): Garantir isolamento por output-dir para evitar mistura de artefatos.
- `wrong_result` (4): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Runtime Event
- [2026-05-01 12:30:27Z] mode=`agent` task=`pg_005` success=`False` category=`execution_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: Resultado vazio (0 linhas).; candidate_2: Resultado vazio (0 linhas).. Revise joins, nomes de coluna e filtros.`

## Runtime Event
- [2026-05-01 12:31:31Z] mode=`agent` task=`pg_007` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-05-01 12:32:22Z] mode=`agent` task=`pg_009` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-05-01 12:34:13Z] mode=`agent` task=`pg_012` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-05-01 12:35:22Z] mode=`agent` task=`pg_014` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Auto Taxonomy (2026-05-01 12:37:32Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `10`
- execution_accuracy_pct: `50.0`

### Category Counts
- `missing_prediction`: `5`
- `wrong_result`: `5`

### Task Examples
- `missing_prediction`:
  - pg_005: missing prediction artifact
  - pg_007: missing prediction artifact
  - pg_009: missing prediction artifact
- `wrong_result`:
  - pg_006: ex=0 without execution error
  - pg_008: ex=0 without execution error
  - pg_015: ex=0 without execution error

### Suggested Interventions
- `missing_prediction` (5): Garantir isolamento por output-dir para evitar mistura de artefatos.
- `wrong_result` (5): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Runtime Event
- [2026-05-01 12:45:04Z] mode=`agent` task=`pg_005` success=`False` category=`execution_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: Resultado vazio (0 linhas).; candidate_2: Resultado vazio (0 linhas).. Revise joins, nomes de coluna e filtros.`

## Runtime Event
- [2026-05-01 12:48:35Z] mode=`agent` task=`pg_012` success=`False` category=`execution_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: Resultado vazio (linha sem conteúdo).; repair_attempt_1: Resultado vazio (linha sem conteúdo).. Revise joins, nomes de coluna e filtros.`

## Runtime Event
- [2026-05-01 12:50:11Z] mode=`agent` task=`pg_014` success=`False` category=`execution_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: top-3 requer LIMIT ou filtro por ranking; repair_attempt_1: top-3 requer LIMIT ou filtro por ranking. Revise joins, nomes de coluna e filtros.`

## Auto Taxonomy (2026-05-01 12:52:18Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `8`
- execution_accuracy_pct: `60.0`

### Category Counts
- `wrong_result`: `5`
- `missing_prediction`: `3`

### Task Examples
- `wrong_result`:
  - pg_006: ex=0 without execution error
  - pg_008: ex=0 without execution error
  - pg_015: ex=0 without execution error
- `missing_prediction`:
  - pg_005: missing prediction artifact
  - pg_012: missing prediction artifact
  - pg_014: missing prediction artifact

### Suggested Interventions
- `wrong_result` (5): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (3): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Runtime Event
- [2026-05-01 13:00:07Z] mode=`agent` task=`pg_014` success=`False` category=`execution_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: top-3 requer LIMIT ou filtro por ranking; repair_attempt_1: top-3 requer LIMIT ou filtro por ranking. Revise joins, nomes de coluna e filtros.`

## Auto Taxonomy (2026-05-01 13:02:15Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `6`
- execution_accuracy_pct: `70.0`

### Category Counts
- `wrong_result`: `5`
- `missing_prediction`: `1`

### Task Examples
- `wrong_result`:
  - pg_006: ex=0 without execution error
  - pg_008: ex=0 without execution error
  - pg_015: ex=0 without execution error
- `missing_prediction`:
  - pg_014: missing prediction artifact

### Suggested Interventions
- `wrong_result` (5): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (1): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Auto Taxonomy (2026-05-01 13:04:04Z)
- mode: `few-shot`
- total_tasks: `20`
- total_error_tasks: `13`
- execution_accuracy_pct: `35.0`

### Category Counts
- `wrong_result`: `12`
- `schema_grounding_error`: `1`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_004: ex=0 without execution error
  - pg_005: ex=0 without execution error
- `schema_grounding_error`:
  - pg_013: psql:<stdin>:12: ERROR:  column d.farm_id does not exist
LINE 6: JOIN public.farm f ON f.id = d.farm_id
                                     ^

### Suggested Interventions
- `wrong_result` (12): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `schema_grounding_error` (1): Aumentar grounding de schema e mapeamentos KPI; reforcar colunas permitidas.

## Auto Taxonomy (2026-05-01 13:07:35Z)
- mode: `few-shot`
- total_tasks: `20`
- total_error_tasks: `15`
- execution_accuracy_pct: `25.0`

### Category Counts
- `wrong_result`: `15`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (15): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-05-01 13:09:29Z)
- mode: `few-shot`
- total_tasks: `20`
- total_error_tasks: `11`
- execution_accuracy_pct: `45.0`

### Category Counts
- `wrong_result`: `10`
- `schema_grounding_error`: `1`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_004: ex=0 without execution error
  - pg_005: ex=0 without execution error
- `schema_grounding_error`:
  - pg_013: psql:<stdin>:14: ERROR:  column d.measure_id does not exist
LINE 9: JOIN public.dado_complementar d ON d.measure_id = m.id
                                           ^

### Suggested Interventions
- `wrong_result` (10): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `schema_grounding_error` (1): Aumentar grounding de schema e mapeamentos KPI; reforcar colunas permitidas.

## Auto Taxonomy (2026-05-01 13:11:22Z)
- mode: `zero-shot`
- total_tasks: `20`
- total_error_tasks: `17`
- execution_accuracy_pct: `15.0`

### Category Counts
- `wrong_result`: `14`
- `execution_error`: `3`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_006: ex=0 without execution error
  - pg_007: ex=0 without execution error
- `execution_error`:
  - pg_005: psql:<stdin>:28: ERROR:  subquery uses ungrouped column "f.id" from outer query
LINE 6: ...  (SELECT SUM(value) FROM measure WHERE farm_id = f.id AND d...
                                                             ^
  - pg_008: psql:<stdin>:11: ERROR:  missing FROM-clause entry for table "f"
LINE 9:     l.name = 'D' AND f.name = 'Parousia'
                             ^
  - pg_018: psql:<stdin>:29: ERROR:  column "l.id" must appear in the GROUP BY clause or be used in an aggregate function
LINE 19:     l.id AS lote,
             ^

### Suggested Interventions
- `wrong_result` (14): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `execution_error` (3): Investigar categoria e adicionar regra/few-shot especifico.

## Auto Taxonomy (2026-05-01 13:12:24Z)
- mode: `few-shot`
- total_tasks: `20`
- total_error_tasks: `11`
- execution_accuracy_pct: `45.0`

### Category Counts
- `wrong_result`: `10`
- `schema_grounding_error`: `1`

### Task Examples
- `wrong_result`:
  - pg_003: ex=0 without execution error
  - pg_004: ex=0 without execution error
  - pg_005: ex=0 without execution error
- `schema_grounding_error`:
  - pg_013: psql:<stdin>:14: ERROR:  column d.measure_id does not exist
LINE 9: JOIN public.dado_complementar d ON d.measure_id = m.id
                                           ^

### Suggested Interventions
- `wrong_result` (10): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `schema_grounding_error` (1): Aumentar grounding de schema e mapeamentos KPI; reforcar colunas permitidas.

## Runtime Event
- [2026-05-01 13:17:46Z] mode=`agent` task=`pg_014` success=`False` category=`execution_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: top-3 requer LIMIT ou filtro por ranking; repair_attempt_1: top-3 requer LIMIT ou filtro por ranking. Revise joins, nomes de coluna e filtros.`

## Auto Taxonomy (2026-05-01 13:19:54Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `6`
- execution_accuracy_pct: `70.0`

### Category Counts
- `wrong_result`: `5`
- `missing_prediction`: `1`

### Task Examples
- `wrong_result`:
  - pg_006: ex=0 without execution error
  - pg_008: ex=0 without execution error
  - pg_015: ex=0 without execution error
- `missing_prediction`:
  - pg_014: missing prediction artifact

### Suggested Interventions
- `wrong_result` (5): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (1): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Auto Taxonomy (2026-05-01 13:56:10Z)
- mode: `zero-shot`
- total_tasks: `30`
- total_error_tasks: `29`
- execution_accuracy_pct: `3.33`

### Category Counts
- `wrong_result`: `25`
- `execution_error`: `3`
- `schema_grounding_error`: `1`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_003: ex=0 without execution error
  - pg_004: ex=0 without execution error
- `execution_error`:
  - pg_019: psql:<stdin>:28: ERROR:  missing FROM-clause entry for table "f"
LINE 17:         AND f.name = 'Parousia'
                     ^
  - pg_025: psql:<stdin>:30: ERROR:  column "l.id" must appear in the GROUP BY clause or be used in an aggregate function
LINE 17:     l.id AS lote,
             ^
  - pg_028: psql:<stdin>:34: ERROR:  aggregate functions are not allowed in GROUP BY
LINE 31:     l.id, AVG(m.value)
                   ^
- `schema_grounding_error`:
  - pg_015: psql:<stdin>:35: ERROR:  column "roi_difference" does not exist
LINE 34:     ABS(roi_difference) ASC
                 ^

### Suggested Interventions
- `wrong_result` (25): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `execution_error` (3): Investigar categoria e adicionar regra/few-shot especifico.
- `schema_grounding_error` (1): Aumentar grounding de schema e mapeamentos KPI; reforcar colunas permitidas.

## Auto Taxonomy (2026-05-01 13:57:53Z)
- mode: `few-shot`
- total_tasks: `30`
- total_error_tasks: `24`
- execution_accuracy_pct: `20.0`

### Category Counts
- `wrong_result`: `22`
- `execution_error`: `1`
- `schema_grounding_error`: `1`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_003: ex=0 without execution error
  - pg_007: ex=0 without execution error
- `execution_error`:
  - pg_012: psql:<stdin>:19: ERROR:  date/time field value out of range: "2026-02-29"
LINE 16: ...EN date_record BETWEEN DATE '2026-02-01' AND DATE '2026-02-2...
                                                              ^
- `schema_grounding_error`:
  - pg_028: psql:<stdin>:15: ERROR:  column d.lote_id does not exist
LINE 8: JOIN public.dado_complementar d ON d.lote_id = l.id AND d.at...
                                           ^
HINT:  Perhaps you meant to reference the colu

### Suggested Interventions
- `wrong_result` (22): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `execution_error` (1): Investigar categoria e adicionar regra/few-shot especifico.
- `schema_grounding_error` (1): Aumentar grounding de schema e mapeamentos KPI; reforcar colunas permitidas.

## Runtime Event
- [2026-05-01 13:59:55Z] mode=`agent` task=`pg_001` success=`False` category=`schema_grounding_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: psql:<stdin>:23: ERROR:  column january_data.total_volume_feb does not exist
LINE 22:   (january_data.total_volume_feb - january_data.total_volume...
            ^
HINT:  Perhaps you meant to`

## Runtime Event
- [2026-05-01 14:01:43Z] mode=`agent` task=`pg_002` success=`False` category=`execution_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: Resultado vazio (0 linhas).; candidate_2: Resultado vazio (0 linhas).. Revise joins, nomes de coluna e filtros.`

## Runtime Event
- [2026-05-01 14:03:28Z] mode=`agent` task=`pg_003` success=`False` category=`execution_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: Resultado vazio (0 linhas).; repair_attempt_1: Resultado vazio (0 linhas).. Revise joins, nomes de coluna e filtros.`

## Runtime Event
- [2026-05-01 14:05:25Z] mode=`agent` task=`pg_007` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-05-01 14:06:14Z] mode=`agent` task=`pg_008` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-05-01 14:07:18Z] mode=`agent` task=`pg_010` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-05-01 14:08:13Z] mode=`agent` task=`pg_012` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-05-01 14:09:57Z] mode=`agent` task=`pg_017` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-05-01 14:11:20Z] mode=`agent` task=`pg_019` success=`False` category=`execution_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: saida por lote requer ORDER BY explicito para resultado deterministico; repair_attempt_1: saida por lote requer ORDER BY explicito para resultado deterministico. Revise joins, nomes de coluna`

## Runtime Event
- [2026-05-01 14:12:07Z] mode=`agent` task=`pg_020` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-05-01 14:13:11Z] mode=`agent` task=`pg_023` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-05-01 14:14:00Z] mode=`agent` task=`pg_024` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-05-01 14:15:54Z] mode=`agent` task=`pg_026` success=`False` category=`execution_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: Resultado vazio (0 linhas).; repair_attempt_1: Resultado vazio (0 linhas).. Revise joins, nomes de coluna e filtros.`

## Runtime Event
- [2026-05-01 14:16:42Z] mode=`agent` task=`pg_027` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-05-01 14:17:23Z] mode=`agent` task=`pg_028` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Auto Taxonomy (2026-05-01 14:18:32Z)
- mode: `agent`
- total_tasks: `30`
- total_error_tasks: `25`
- execution_accuracy_pct: `16.67`

### Category Counts
- `missing_prediction`: `15`
- `wrong_result`: `10`

### Task Examples
- `missing_prediction`:
  - pg_001: missing prediction artifact
  - pg_002: missing prediction artifact
  - pg_003: missing prediction artifact
- `wrong_result`:
  - pg_004: ex=0 without execution error
  - pg_006: ex=0 without execution error
  - pg_011: ex=0 without execution error

### Suggested Interventions
- `missing_prediction` (15): Garantir isolamento por output-dir para evitar mistura de artefatos.
- `wrong_result` (10): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-05-05 22:17:26Z)
- mode: `zero-shot`
- total_tasks: `50`
- total_error_tasks: `43`
- execution_accuracy_pct: `14.0`

### Category Counts
- `wrong_result`: `38`
- `execution_error`: `5`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error
- `execution_error`:
  - pg_033: psql:<stdin>:11: ERROR:  missing FROM-clause entry for table "f"
LINE 9:     f.name = 'Parousia'
            ^
  - pg_038: psql:<stdin>:7: ERROR:  missing FROM-clause entry for table "f"
LINE 4: WHERE f.name = 'Parousia'
              ^
  - pg_041: psql:<stdin>:6: ERROR:  missing FROM-clause entry for table "f"
LINE 4: WHERE f.name = 'Parousia'
              ^

### Suggested Interventions
- `wrong_result` (38): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `execution_error` (5): Investigar categoria e adicionar regra/few-shot especifico.

## Auto Taxonomy (2026-05-05 22:19:33Z)
- mode: `few-shot`
- total_tasks: `50`
- total_error_tasks: `23`
- execution_accuracy_pct: `54.0`

### Category Counts
- `wrong_result`: `22`
- `schema_grounding_error`: `1`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_011: ex=0 without execution error
- `schema_grounding_error`:
  - pg_046: psql:<stdin>:4: ERROR:  column "created_at" does not exist
LINE 3: ORDER BY created_at DESC
                 ^

### Suggested Interventions
- `wrong_result` (22): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `schema_grounding_error` (1): Aumentar grounding de schema e mapeamentos KPI; reforcar colunas permitidas.

## Runtime Event
- [2026-05-05 22:21:26Z] mode=`agent` task=`pg_005` success=`False` category=`execution_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: top-5 requer LIMIT ou filtro por ranking; repair_attempt_1: top-5 requer LIMIT ou filtro por ranking. Revise joins, nomes de coluna e filtros.`

## Runtime Event
- [2026-05-05 22:22:22Z] mode=`agent` task=`pg_006` success=`False` category=`execution_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: top-5 requer LIMIT ou filtro por ranking; repair_attempt_1: top-5 requer LIMIT ou filtro por ranking. Revise joins, nomes de coluna e filtros.`

## Runtime Event
- [2026-05-05 22:24:23Z] mode=`agent` task=`pg_014` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-05-05 22:25:23Z] mode=`agent` task=`pg_015` success=`False` category=`execution_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: saida por lote requer ORDER BY explicito para resultado deterministico; repair_attempt_1: saida por lote requer ORDER BY explicito para resultado deterministico. Revise joins, nomes de coluna`

## Runtime Event
- [2026-05-05 22:26:55Z] mode=`agent` task=`pg_017` success=`False` category=`execution_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: saida por lote requer ORDER BY explicito para resultado deterministico; repair_attempt_1: saida por lote requer ORDER BY explicito para resultado deterministico. Revise joins, nomes de coluna`

## Runtime Event
- [2026-05-05 22:28:27Z] mode=`agent` task=`pg_021` success=`False` category=`output_contract_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: top-10 requer LIMIT ou filtro por ranking; repair_attempt_1: contrato de resultado: top-N de valores requer colunas de contexto (ex.: lote,data,valor).. Revise joins, nomes de coluna e filtro`

## Runtime Event
- [2026-05-05 22:29:01Z] mode=`agent` task=`pg_022` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-05-05 22:30:53Z] mode=`agent` task=`pg_030` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-05-05 22:31:26Z] mode=`agent` task=`pg_031` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-05-05 22:34:50Z] mode=`agent` task=`pg_042` success=`False` category=`execution_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: saida por lote requer ORDER BY explicito para resultado deterministico; repair_attempt_1: Resultado vazio (0 linhas).. Revise joins, nomes de coluna e filtros.`

## Runtime Event
- [2026-05-05 22:36:07Z] mode=`agent` task=`pg_046` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-05-05 22:36:42Z] mode=`agent` task=`pg_047` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Auto Taxonomy (2026-05-05 22:37:21Z)
- mode: `agent`
- total_tasks: `50`
- total_error_tasks: `39`
- execution_accuracy_pct: `22.0`

### Category Counts
- `wrong_result`: `27`
- `missing_prediction`: `12`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_004: ex=0 without execution error
- `missing_prediction`:
  - pg_005: missing prediction artifact
  - pg_006: missing prediction artifact
  - pg_014: missing prediction artifact

### Suggested Interventions
- `wrong_result` (27): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (12): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Auto Taxonomy (2026-05-05 22:47:36Z)
- mode: `zero-shot`
- total_tasks: `50`
- total_error_tasks: `43`
- execution_accuracy_pct: `14.0`

### Category Counts
- `wrong_result`: `38`
- `execution_error`: `5`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error
- `execution_error`:
  - pg_033: psql:<stdin>:11: ERROR:  missing FROM-clause entry for table "f"
LINE 9:     f.name = 'Parousia'
            ^
  - pg_038: psql:<stdin>:7: ERROR:  missing FROM-clause entry for table "f"
LINE 4: WHERE f.name = 'Parousia'
              ^
  - pg_041: psql:<stdin>:6: ERROR:  missing FROM-clause entry for table "f"
LINE 4: WHERE f.name = 'Parousia'
              ^

### Suggested Interventions
- `wrong_result` (38): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `execution_error` (5): Investigar categoria e adicionar regra/few-shot especifico.

## Auto Taxonomy (2026-05-05 22:49:44Z)
- mode: `few-shot`
- total_tasks: `50`
- total_error_tasks: `23`
- execution_accuracy_pct: `54.0`

### Category Counts
- `wrong_result`: `22`
- `schema_grounding_error`: `1`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_011: ex=0 without execution error
- `schema_grounding_error`:
  - pg_046: psql:<stdin>:4: ERROR:  column "created_at" does not exist
LINE 3: ORDER BY created_at DESC
                 ^

### Suggested Interventions
- `wrong_result` (22): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `schema_grounding_error` (1): Aumentar grounding de schema e mapeamentos KPI; reforcar colunas permitidas.

## Runtime Event
- [2026-05-05 22:53:04Z] mode=`agent` task=`pg_014` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-05-05 22:55:11Z] mode=`agent` task=`pg_017` success=`False` category=`execution_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: Resultado vazio (0 linhas).; candidate_2: Resultado vazio (0 linhas).. Revise joins, nomes de coluna e filtros.`

## Runtime Event
- [2026-05-05 22:56:42Z] mode=`agent` task=`pg_021` success=`False` category=`output_contract_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: top-N de valores requer colunas de contexto (ex.: lote,data,valor).; candidate_2: contrato de resultado: top-N de valores requer colunas de contexto (ex.: lote,data,val`

## Runtime Event
- [2026-05-05 22:57:17Z] mode=`agent` task=`pg_022` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-05-05 22:59:13Z] mode=`agent` task=`pg_030` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-05-05 22:59:44Z] mode=`agent` task=`pg_031` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-05-05 23:03:23Z] mode=`agent` task=`pg_042` success=`False` category=`execution_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: Resultado vazio (0 linhas).; repair_attempt_1: Resultado vazio (0 linhas).. Revise joins, nomes de coluna e filtros.`

## Runtime Event
- [2026-05-05 23:04:44Z] mode=`agent` task=`pg_047` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Auto Taxonomy (2026-05-05 23:05:25Z)
- mode: `agent`
- total_tasks: `50`
- total_error_tasks: `39`
- execution_accuracy_pct: `22.0`

### Category Counts
- `wrong_result`: `31`
- `missing_prediction`: `8`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_004: ex=0 without execution error
- `missing_prediction`:
  - pg_014: missing prediction artifact
  - pg_017: missing prediction artifact
  - pg_021: missing prediction artifact

### Suggested Interventions
- `wrong_result` (31): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (8): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Auto Taxonomy (2026-05-05 23:14:42Z)
- mode: `zero-shot`
- total_tasks: `50`
- total_error_tasks: `43`
- execution_accuracy_pct: `14.0`

### Category Counts
- `wrong_result`: `38`
- `execution_error`: `5`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error
- `execution_error`:
  - pg_033: psql:<stdin>:11: ERROR:  missing FROM-clause entry for table "f"
LINE 9:     f.name = 'Parousia'
            ^
  - pg_038: psql:<stdin>:7: ERROR:  missing FROM-clause entry for table "f"
LINE 4: WHERE f.name = 'Parousia'
              ^
  - pg_041: psql:<stdin>:6: ERROR:  missing FROM-clause entry for table "f"
LINE 4: WHERE f.name = 'Parousia'
              ^

### Suggested Interventions
- `wrong_result` (38): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `execution_error` (5): Investigar categoria e adicionar regra/few-shot especifico.

## Auto Taxonomy (2026-05-05 23:16:49Z)
- mode: `few-shot`
- total_tasks: `50`
- total_error_tasks: `23`
- execution_accuracy_pct: `54.0`

### Category Counts
- `wrong_result`: `22`
- `schema_grounding_error`: `1`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_011: ex=0 without execution error
- `schema_grounding_error`:
  - pg_046: psql:<stdin>:4: ERROR:  column "created_at" does not exist
LINE 3: ORDER BY created_at DESC
                 ^

### Suggested Interventions
- `wrong_result` (22): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `schema_grounding_error` (1): Aumentar grounding de schema e mapeamentos KPI; reforcar colunas permitidas.

## Auto Taxonomy (2026-05-05 23:27:18Z)
- mode: `agent`
- total_tasks: `50`
- total_error_tasks: `39`
- execution_accuracy_pct: `22.0`

### Category Counts
- `wrong_result`: `39`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_004: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (39): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-05-05 23:41:06Z)
- mode: `agent`
- total_tasks: `50`
- total_error_tasks: `39`
- execution_accuracy_pct: `22.0`

### Category Counts
- `wrong_result`: `39`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_004: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (39): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-05-05 23:55:46Z)
- mode: `agent`
- total_tasks: `50`
- total_error_tasks: `39`
- execution_accuracy_pct: `22.0`

### Category Counts
- `wrong_result`: `39`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_004: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (39): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-05-06 00:08:47Z)
- mode: `agent`
- total_tasks: `50`
- total_error_tasks: `39`
- execution_accuracy_pct: `22.0`

### Category Counts
- `wrong_result`: `39`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_004: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (39): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-05-06 00:43:17Z)
- mode: `agent`
- total_tasks: `50`
- total_error_tasks: `37`
- execution_accuracy_pct: `26.0`

### Category Counts
- `wrong_result`: `37`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_004: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (37): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Runtime Event
- [2026-05-06 00:50:07Z] mode=`agent` task=`pg_007` success=`False` category=`output_contract_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: saida por indicador requer coluna de indicador no resultado.; repair_attempt_1: contrato de resultado: saida por indicador requer coluna de indicador no resultado.. Rev`

## Runtime Event
- [2026-05-06 00:52:02Z] mode=`agent` task=`pg_013` success=`False` category=`output_contract_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: saida por indicador requer coluna de indicador no resultado.; repair_attempt_1: contrato de resultado: saida por indicador requer coluna de indicador no resultado.. Rev`

## Runtime Event
- [2026-05-06 00:53:02Z] mode=`agent` task=`pg_014` success=`False` category=`output_contract_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: saida por indicador requer coluna de indicador no resultado.; repair_attempt_1: contrato de resultado: saida por indicador requer coluna de indicador no resultado.. Rev`

## Runtime Event
- [2026-05-06 00:58:50Z] mode=`agent` task=`pg_038` success=`False` category=`output_contract_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: saida por lote requer coluna de lote no resultado.; repair_attempt_1: contrato de resultado: saida por lote requer coluna de lote no resultado.. Revise joins, nomes de `

## Auto Taxonomy (2026-05-06 01:01:43Z)
- mode: `agent`
- total_tasks: `50`
- total_error_tasks: `37`
- execution_accuracy_pct: `26.0`

### Category Counts
- `wrong_result`: `33`
- `missing_prediction`: `4`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_004: ex=0 without execution error
- `missing_prediction`:
  - pg_007: missing prediction artifact
  - pg_013: missing prediction artifact
  - pg_014: missing prediction artifact

### Suggested Interventions
- `wrong_result` (33): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (4): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Runtime Event
- [2026-05-06 01:16:55Z] mode=`agent` task=`pg_007` success=`False` category=`output_contract_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: saida por indicador requer coluna de indicador no resultado.; repair_attempt_1: contrato de resultado: saida por indicador requer coluna de indicador no resultado.. Rev`

## Runtime Event
- [2026-05-06 01:19:14Z] mode=`agent` task=`pg_013` success=`False` category=`output_contract_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: saida por indicador requer coluna de indicador no resultado.; repair_attempt_1: contrato de resultado: saida por indicador requer coluna de indicador no resultado.. Rev`

## Runtime Event
- [2026-05-06 01:20:15Z] mode=`agent` task=`pg_014` success=`False` category=`output_contract_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: saida por indicador requer coluna de indicador no resultado.; repair_attempt_1: contrato de resultado: saida por indicador requer coluna de indicador no resultado.. Rev`

## Runtime Event
- [2026-05-06 01:27:41Z] mode=`agent` task=`pg_038` success=`False` category=`output_contract_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: saida por lote requer coluna de lote no resultado.; repair_attempt_1: contrato de resultado: saida por lote requer coluna de lote no resultado.. Revise joins, nomes de `

## Auto Taxonomy (2026-05-06 01:31:24Z)
- mode: `agent`
- total_tasks: `50`
- total_error_tasks: `37`
- execution_accuracy_pct: `26.0`

### Category Counts
- `wrong_result`: `33`
- `missing_prediction`: `4`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_004: ex=0 without execution error
- `missing_prediction`:
  - pg_007: missing prediction artifact
  - pg_013: missing prediction artifact
  - pg_014: missing prediction artifact

### Suggested Interventions
- `wrong_result` (33): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (4): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Auto Taxonomy (2026-05-07 00:19:41Z)
- mode: `zero-shot`
- total_tasks: `20`
- total_error_tasks: `20`
- execution_accuracy_pct: `0.0`

### Category Counts
- `wrong_result`: `17`
- `execution_error`: `3`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error
- `execution_error`:
  - pg_005: psql:<stdin>:28: ERROR:  subquery uses ungrouped column "f.id" from outer query
LINE 6: ...  (SELECT SUM(value) FROM measure WHERE farm_id = f.id AND d...
                                                             ^
  - pg_008: psql:<stdin>:11: ERROR:  missing FROM-clause entry for table "f"
LINE 9:     l.name = 'D' AND f.name = 'Parousia'
                             ^
  - pg_018: psql:<stdin>:29: ERROR:  column "l.id" must appear in the GROUP BY clause or be used in an aggregate function
LINE 19:     l.id AS lote,
             ^

### Suggested Interventions
- `wrong_result` (17): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `execution_error` (3): Investigar categoria e adicionar regra/few-shot especifico.

## Auto Taxonomy (2026-05-07 00:20:43Z)
- mode: `few-shot`
- total_tasks: `20`
- total_error_tasks: `20`
- execution_accuracy_pct: `0.0`

### Category Counts
- `wrong_result`: `19`
- `schema_grounding_error`: `1`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error
- `schema_grounding_error`:
  - pg_013: psql:<stdin>:14: ERROR:  column d.measure_id does not exist
LINE 9: JOIN public.dado_complementar d ON d.measure_id = m.id
                                           ^

### Suggested Interventions
- `wrong_result` (19): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `schema_grounding_error` (1): Aumentar grounding de schema e mapeamentos KPI; reforcar colunas permitidas.

## Auto Taxonomy (2026-05-07 00:26:54Z)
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

## Auto Taxonomy (2026-05-07 00:28:53Z)
- mode: `zero-shot`
- total_tasks: `50`
- total_error_tasks: `43`
- execution_accuracy_pct: `14.0`

### Category Counts
- `wrong_result`: `38`
- `execution_error`: `5`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error
- `execution_error`:
  - pg_033: psql:<stdin>:11: ERROR:  missing FROM-clause entry for table "f"
LINE 9:     f.name = 'Parousia'
            ^
  - pg_038: psql:<stdin>:7: ERROR:  missing FROM-clause entry for table "f"
LINE 4: WHERE f.name = 'Parousia'
              ^
  - pg_041: psql:<stdin>:6: ERROR:  missing FROM-clause entry for table "f"
LINE 4: WHERE f.name = 'Parousia'
              ^

### Suggested Interventions
- `wrong_result` (38): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `execution_error` (5): Investigar categoria e adicionar regra/few-shot especifico.

## Auto Taxonomy (2026-05-07 00:31:03Z)
- mode: `few-shot`
- total_tasks: `50`
- total_error_tasks: `23`
- execution_accuracy_pct: `54.0`

### Category Counts
- `wrong_result`: `22`
- `schema_grounding_error`: `1`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_011: ex=0 without execution error
- `schema_grounding_error`:
  - pg_046: psql:<stdin>:4: ERROR:  column "created_at" does not exist
LINE 3: ORDER BY created_at DESC
                 ^

### Suggested Interventions
- `wrong_result` (22): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `schema_grounding_error` (1): Aumentar grounding de schema e mapeamentos KPI; reforcar colunas permitidas.

## Auto Taxonomy (2026-05-07 00:41:42Z)
- mode: `agent`
- total_tasks: `50`
- total_error_tasks: `37`
- execution_accuracy_pct: `26.0`

### Category Counts
- `wrong_result`: `37`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_004: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (37): Reforcar exemplos de logica de negocio e ordenacao deterministica.
