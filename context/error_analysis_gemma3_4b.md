# Error Analysis: `gemma3:4b`

Generated automatically on 2026-04-24T02:23:48.267701+00:00.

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


## Auto Taxonomy (2026-04-24 02:24:29Z)
- mode: `zero-shot`
- total_tasks: `20`
- total_error_tasks: `20`
- execution_accuracy_pct: `0.0`

### Category Counts
- `schema_grounding_error`: `19`
- `missing_prediction`: `1`

### Task Examples
- `schema_grounding_error`:
  - pg_001: psql:<stdin>:5: ERROR:  relation "production" does not exist
LINE 3: FROM production
             ^
  - pg_002: psql:<stdin>:5: ERROR:  relation "producao" does not exist
LINE 3: FROM Producao
             ^
  - pg_004: psql:<stdin>:5: ERROR:  relation "producoes" does not exist
LINE 2: FROM Producoes
             ^
- `missing_prediction`:
  - pg_003: missing prediction artifact

### Suggested Interventions
- `schema_grounding_error` (19): Aumentar grounding de schema e mapeamentos KPI; reforcar colunas permitidas.
- `missing_prediction` (1): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Auto Taxonomy (2026-04-24 02:25:13Z)
- mode: `few-shot`
- total_tasks: `20`
- total_error_tasks: `14`
- execution_accuracy_pct: `30.0`

### Category Counts
- `wrong_result`: `13`
- `execution_error`: `1`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error
- `execution_error`:
  - pg_012: psql:<stdin>:10: ERROR:  column "l.id" must appear in the GROUP BY clause or be used in an aggregate function
LINE 10:   l.id;
           ^

### Suggested Interventions
- `wrong_result` (13): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `execution_error` (1): Investigar categoria e adicionar regra/few-shot especifico.

## Runtime Event
- [2026-04-24 02:26:16Z] mode=`agent` task=`pg_004` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: Resultado vazio (0 linhas).; repair_attempt_1: 'mais recente de cada lote' requer DISTINCT ON ou ROW_NUMBER PARTITION BY lote. Revise joins, nomes de coluna e filtros.`

## Runtime Event
- [2026-04-24 02:27:19Z] mode=`agent` task=`pg_008` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: Resultado vazio (0 linhas).; repair_attempt_1: pergunta de recencia singular deve retornar apenas metrica e data. Revise joins, nomes de coluna e filtros.`

## Runtime Event
- [2026-04-24 02:28:20Z] mode=`agent` task=`pg_010` success=`False` category=`output_contract_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: pergunta escalar requer exatamente 1 linha e 1 coluna.; repair_attempt_1: contrato de resultado: pergunta escalar requer exatamente 1 linha e 1 coluna.. Revise joins, n`

## Runtime Event
- [2026-04-24 02:28:46Z] mode=`agent` task=`pg_011` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: Resultado vazio (0 linhas).; repair_attempt_1: 'mais recente de cada lote' requer DISTINCT ON ou ROW_NUMBER PARTITION BY lote. Revise joins, nomes de coluna e filtros.`

## Runtime Event
- [2026-04-24 02:29:55Z] mode=`agent` task=`pg_014` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: Resultado vazio (0 linhas).; repair_attempt_1: Resultado vazio (0 linhas).. Revise joins, nomes de coluna e filtros.`

## Runtime Event
- [2026-04-24 02:30:44Z] mode=`agent` task=`pg_017` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: Resultado vazio (0 linhas).; repair_attempt_1: dado_complementar mais recente requer estrategia por atributo (DISTINCT ON/ROW_NUMBER). Revise joins, nomes de coluna e filtros.`

## Auto Taxonomy (2026-04-24 02:31:36Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `16`
- execution_accuracy_pct: `25.0`

### Category Counts
- `wrong_result`: `10`
- `missing_prediction`: `5`
- `execution_error`: `1`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error
- `missing_prediction`:
  - pg_004: missing prediction artifact
  - pg_008: missing prediction artifact
  - pg_010: missing prediction artifact
- `execution_error`:
  - pg_014: Falha de execução SQL. Último erro: candidate_1: Resultado vazio (0 linhas).; repair_attempt_1: Resultado vazio (0 linhas).. Revise joins, nomes de coluna e filtros.

### Suggested Interventions
- `wrong_result` (10): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (5): Garantir isolamento por output-dir para evitar mistura de artefatos.
- `execution_error` (1): Investigar categoria e adicionar regra/few-shot especifico.

## Auto Taxonomy (2026-04-24 02:33:07Z)
- mode: `zero-shot`
- total_tasks: `20`
- total_error_tasks: `20`
- execution_accuracy_pct: `0.0`

### Category Counts
- `schema_grounding_error`: `19`
- `missing_prediction`: `1`

### Task Examples
- `schema_grounding_error`:
  - pg_001: psql:<stdin>:5: ERROR:  relation "production" does not exist
LINE 3: FROM production
             ^
  - pg_002: psql:<stdin>:5: ERROR:  relation "producao" does not exist
LINE 3: FROM Producao
             ^
  - pg_004: psql:<stdin>:5: ERROR:  relation "producoes" does not exist
LINE 2: FROM Producoes
             ^
- `missing_prediction`:
  - pg_003: missing prediction artifact

### Suggested Interventions
- `schema_grounding_error` (19): Aumentar grounding de schema e mapeamentos KPI; reforcar colunas permitidas.
- `missing_prediction` (1): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Auto Taxonomy (2026-04-24 02:33:51Z)
- mode: `few-shot`
- total_tasks: `20`
- total_error_tasks: `14`
- execution_accuracy_pct: `30.0`

### Category Counts
- `wrong_result`: `13`
- `execution_error`: `1`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error
- `execution_error`:
  - pg_012: psql:<stdin>:10: ERROR:  column "l.id" must appear in the GROUP BY clause or be used in an aggregate function
LINE 10:   l.id;
           ^

### Suggested Interventions
- `wrong_result` (13): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `execution_error` (1): Investigar categoria e adicionar regra/few-shot especifico.

## Runtime Event
- [2026-04-24 02:34:54Z] mode=`agent` task=`pg_004` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: Resultado vazio (0 linhas).; repair_attempt_1: 'mais recente de cada lote' requer DISTINCT ON ou ROW_NUMBER PARTITION BY lote. Revise joins, nomes de coluna e filtros.`

## Runtime Event
- [2026-04-24 02:35:57Z] mode=`agent` task=`pg_008` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: Resultado vazio (0 linhas).; repair_attempt_1: pergunta de recencia singular deve retornar apenas metrica e data. Revise joins, nomes de coluna e filtros.`

## Runtime Event
- [2026-04-24 02:36:25Z] mode=`agent` task=`pg_009` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: Resultado vazio (0 linhas).; repair_attempt_1: Resultado vazio (0 linhas).. Revise joins, nomes de coluna e filtros.`

## Runtime Event
- [2026-04-24 02:36:53Z] mode=`agent` task=`pg_010` success=`False` category=`output_contract_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: pergunta escalar requer exatamente 1 linha e 1 coluna.; repair_attempt_1: contrato de resultado: pergunta escalar requer exatamente 1 linha e 1 coluna.. Revise joins, n`

## Runtime Event
- [2026-04-24 02:37:19Z] mode=`agent` task=`pg_011` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: Resultado vazio (0 linhas).; repair_attempt_1: 'mais recente de cada lote' requer DISTINCT ON ou ROW_NUMBER PARTITION BY lote. Revise joins, nomes de coluna e filtros.`

## Runtime Event
- [2026-04-24 02:38:47Z] mode=`agent` task=`pg_017` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: Resultado vazio (0 linhas).; repair_attempt_1: dado_complementar mais recente requer estrategia por atributo (DISTINCT ON/ROW_NUMBER). Revise joins, nomes de coluna e filtros.`

## Runtime Event
- [2026-04-24 02:39:13Z] mode=`agent` task=`pg_018` success=`False` category=`output_contract_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: bucket mensal deve estar em formato date YYYY-MM-DD.; repair_attempt_1: pergunta mensal requer DATE_TRUNC('month', ...). Revise joins, nomes de coluna e filtros.`

## Auto Taxonomy (2026-04-24 02:39:33Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `15`
- execution_accuracy_pct: `30.0`

### Category Counts
- `wrong_result`: `8`
- `missing_prediction`: `5`
- `execution_error`: `1`
- `output_contract_error`: `1`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error
- `missing_prediction`:
  - pg_004: missing prediction artifact
  - pg_008: missing prediction artifact
  - pg_010: missing prediction artifact
- `execution_error`:
  - pg_009: Falha de execução SQL. Último erro: candidate_1: Resultado vazio (0 linhas).; repair_attempt_1: Resultado vazio (0 linhas).. Revise joins, nomes de coluna e filtros.
- `output_contract_error`:
  - pg_018: Falha de execução SQL. Último erro: candidate_1: contrato de resultado: bucket mensal deve estar em formato date YYYY-MM-DD.; repair_attempt_1: pergunta mensal requer DATE_TRUNC('month', ...). Revise joins, nomes de colu

### Suggested Interventions
- `wrong_result` (8): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (5): Garantir isolamento por output-dir para evitar mistura de artefatos.
- `execution_error` (1): Investigar categoria e adicionar regra/few-shot especifico.
- `output_contract_error` (1): Reforcar prompt/few-shot de shape/ordem/alias; validar contrato antes de aceitar SQL.

## Auto Taxonomy (2026-04-24 02:40:32Z)
- mode: `zero-shot`
- total_tasks: `20`
- total_error_tasks: `20`
- execution_accuracy_pct: `0.0`

### Category Counts
- `schema_grounding_error`: `19`
- `missing_prediction`: `1`

### Task Examples
- `schema_grounding_error`:
  - pg_001: psql:<stdin>:5: ERROR:  relation "production" does not exist
LINE 3: FROM production
             ^
  - pg_002: psql:<stdin>:5: ERROR:  relation "producao" does not exist
LINE 3: FROM Producao
             ^
  - pg_004: psql:<stdin>:5: ERROR:  relation "produtos" does not exist
LINE 2: FROM produtos
             ^
- `missing_prediction`:
  - pg_003: missing prediction artifact

### Suggested Interventions
- `schema_grounding_error` (19): Aumentar grounding de schema e mapeamentos KPI; reforcar colunas permitidas.
- `missing_prediction` (1): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Auto Taxonomy (2026-04-24 02:41:16Z)
- mode: `few-shot`
- total_tasks: `20`
- total_error_tasks: `14`
- execution_accuracy_pct: `30.0`

### Category Counts
- `wrong_result`: `13`
- `execution_error`: `1`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error
- `execution_error`:
  - pg_012: psql:<stdin>:10: ERROR:  column "l.id" must appear in the GROUP BY clause or be used in an aggregate function
LINE 10:   l.id;
           ^

### Suggested Interventions
- `wrong_result` (13): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `execution_error` (1): Investigar categoria e adicionar regra/few-shot especifico.

## Runtime Event
- [2026-04-24 02:43:27Z] mode=`agent` task=`pg_008` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: Resultado vazio (0 linhas).; repair_attempt_1: pergunta de recencia singular deve retornar apenas metrica e data. Revise joins, nomes de coluna e filtros.`

## Runtime Event
- [2026-04-24 02:43:57Z] mode=`agent` task=`pg_009` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: Resultado vazio (0 linhas).; repair_attempt_1: Resultado vazio (0 linhas).. Revise joins, nomes de coluna e filtros.`

## Runtime Event
- [2026-04-24 02:44:26Z] mode=`agent` task=`pg_010` success=`False` category=`output_contract_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: pergunta escalar requer exatamente 1 linha e 1 coluna.; repair_attempt_1: contrato de resultado: pergunta escalar requer exatamente 1 linha e 1 coluna.. Revise joins, n`

## Runtime Event
- [2026-04-24 02:44:55Z] mode=`agent` task=`pg_011` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: Resultado vazio (0 linhas).; repair_attempt_1: 'mais recente de cada lote' requer DISTINCT ON ou ROW_NUMBER PARTITION BY lote. Revise joins, nomes de coluna e filtros.`

## Runtime Event
- [2026-04-24 02:46:43Z] mode=`agent` task=`pg_017` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`Falha de execução SQL. Último erro: candidate_1: Resultado vazio (0 linhas).; repair_attempt_1: sem SQL retornado. Revise joins, nomes de coluna e filtros.`

## Auto Taxonomy (2026-04-24 02:47:31Z)
- mode: `agent`
- total_tasks: `20`
- total_error_tasks: `15`
- execution_accuracy_pct: `25.0`

### Category Counts
- `wrong_result`: `10`
- `missing_prediction`: `5`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error
- `missing_prediction`:
  - pg_008: missing prediction artifact
  - pg_009: missing prediction artifact
  - pg_010: missing prediction artifact

### Suggested Interventions
- `wrong_result` (10): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (5): Garantir isolamento por output-dir para evitar mistura de artefatos.
