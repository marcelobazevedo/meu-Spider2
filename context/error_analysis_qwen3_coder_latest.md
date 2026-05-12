# Error Analysis: `qwen3-coder:latest`

Generated automatically on 2026-05-07T00:48:46.873777+00:00.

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


## Runtime Event
- [2026-05-07 00:53:17Z] mode=`agent` task=`pg_012` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-05-07 00:58:20Z] mode=`agent` task=`pg_030` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-05-07 01:00:38Z] mode=`agent` task=`pg_037` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-05-07 01:03:00Z] mode=`agent` task=`pg_043` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-05-07 01:04:11Z] mode=`agent` task=`pg_047` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Auto Taxonomy (2026-05-07 01:05:04Z)
- mode: `agent`
- total_tasks: `50`
- total_error_tasks: `35`
- execution_accuracy_pct: `30.0`

### Category Counts
- `wrong_result`: `30`
- `missing_prediction`: `5`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_005: ex=0 without execution error
- `missing_prediction`:
  - pg_012: missing prediction artifact
  - pg_030: missing prediction artifact
  - pg_037: missing prediction artifact

### Suggested Interventions
- `wrong_result` (30): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (5): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Runtime Event
- [2026-05-07 01:12:27Z] mode=`agent` task=`pg_012` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-05-07 01:17:21Z] mode=`agent` task=`pg_030` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-05-07 01:19:31Z] mode=`agent` task=`pg_037` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Auto Taxonomy (2026-05-07 01:22:50Z)
- mode: `agent`
- total_tasks: `50`
- total_error_tasks: `34`
- execution_accuracy_pct: `32.0`

### Category Counts
- `wrong_result`: `31`
- `missing_prediction`: `3`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_005: ex=0 without execution error
- `missing_prediction`:
  - pg_012: missing prediction artifact
  - pg_030: missing prediction artifact
  - pg_037: missing prediction artifact

### Suggested Interventions
- `wrong_result` (31): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (3): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Auto Taxonomy (2026-05-07 01:38:03Z)
- mode: `agent`
- total_tasks: `50`
- total_error_tasks: `31`
- execution_accuracy_pct: `38.0`

### Category Counts
- `wrong_result`: `31`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_007: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (31): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-05-07 01:42:37Z)
- mode: `zero-shot`
- total_tasks: `50`
- total_error_tasks: `41`
- execution_accuracy_pct: `18.0`

### Category Counts
- `wrong_result`: `41`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (41): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-05-07 01:44:56Z)
- mode: `few-shot`
- total_tasks: `50`
- total_error_tasks: `21`
- execution_accuracy_pct: `58.0`

### Category Counts
- `wrong_result`: `21`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_007: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (21): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-05-07 01:57:38Z)
- mode: `agent`
- total_tasks: `50`
- total_error_tasks: `31`
- execution_accuracy_pct: `38.0`

### Category Counts
- `wrong_result`: `31`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_007: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (31): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Runtime Event
- [2026-05-07 23:33:36Z] mode=`agent` task=`pg_008` success=`False` category=`execution_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: pergunta por grupo com agregação requer GROUP BY ou estratégia equivalente; repair_attempt_1: pergunta por grupo com agregação requer GROUP BY ou estratégia equivalente. Revise joins, nomes d`

## Runtime Event
- [2026-05-07 23:35:17Z] mode=`agent` task=`pg_012` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-05-07 23:35:18Z] mode=`agent` task=`pg_012` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-05-07 23:38:07Z] mode=`agent` task=`pg_037` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-05-07 23:39:05Z] mode=`agent` task=`pg_008` success=`False` category=`execution_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: pergunta por grupo com agregação requer GROUP BY ou estratégia equivalente; repair_attempt_1: pergunta por grupo com agregação requer GROUP BY ou estratégia equivalente. Revise joins, nomes d`

## Runtime Event
- [2026-05-07 23:40:37Z] mode=`agent` task=`pg_012` success=`False` category=`output_contract_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: contrato de resultado: recencia por grupo requer ao menos 3 colunas (grupo,data,valor).; repair_attempt_1: recência por indicador deve projetar k.name_kpi.. Revise joins, nomes de coluna e fi`

## Auto Taxonomy (2026-05-07 23:41:27Z)
- mode: `agent`
- total_tasks: `50`
- total_error_tasks: `50`
- execution_accuracy_pct: `0.0`

### Category Counts
- `execution_error`: `49`
- `output_contract_error`: `1`

### Task Examples
- `execution_error`:
  - pg_001: permission denied while trying to connect to the docker API at unix:///var/run/docker.sock
  - pg_002: permission denied while trying to connect to the docker API at unix:///var/run/docker.sock
  - pg_003: permission denied while trying to connect to the docker API at unix:///var/run/docker.sock
- `output_contract_error`:
  - pg_012: Falha de execução SQL. Último erro: candidate_1: contrato de resultado: recencia por grupo requer ao menos 3 colunas (grupo,data,valor).; repair_attempt_1: recência por indicador deve projetar k.name_kpi.. Revise joins, 

### Suggested Interventions
- `execution_error` (49): Investigar categoria e adicionar regra/few-shot especifico.
- `output_contract_error` (1): Reforcar prompt/few-shot de shape/ordem/alias; validar contrato antes de aceitar SQL.

## Runtime Event
- [2026-05-07 23:42:28Z] mode=`agent` task=`pg_037` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-05-07 23:44:59Z] mode=`agent` task=`pg_046` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Auto Taxonomy (2026-05-07 23:46:11Z)
- mode: `agent`
- total_tasks: `50`
- total_error_tasks: `33`
- execution_accuracy_pct: `36.0`

### Category Counts
- `wrong_result`: `29`
- `generation_failure`: `2`
- `execution_error`: `1`
- `output_contract_error`: `1`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_004: ex=0 without execution error
- `generation_failure`:
  - pg_037: Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.
  - pg_046: Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.
- `execution_error`:
  - pg_008: Falha de execução SQL. Último erro: candidate_1: pergunta por grupo com agregação requer GROUP BY ou estratégia equivalente; repair_attempt_1: pergunta por grupo com agregação requer GROUP BY ou estratégia equivalente. R
- `output_contract_error`:
  - pg_012: Falha de execução SQL. Último erro: candidate_1: contrato de resultado: recencia por grupo requer ao menos 3 colunas (grupo,data,valor).; repair_attempt_1: recência por indicador deve projetar k.name_kpi.. Revise joins, 

### Suggested Interventions
- `wrong_result` (29): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `generation_failure` (2): Reduzir rigidez excessiva de guardrails e melhorar prompt de repair para gerar candidato valido.
- `execution_error` (1): Investigar categoria e adicionar regra/few-shot especifico.
- `output_contract_error` (1): Reforcar prompt/few-shot de shape/ordem/alias; validar contrato antes de aceitar SQL.

## Runtime Event
- [2026-05-07 23:47:19Z] mode=`agent` task=`pg_037` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Auto Taxonomy (2026-05-08 00:28:52Z)
- mode: `agent`
- total_tasks: `50`
- total_error_tasks: `50`
- execution_accuracy_pct: `0.0`

### Category Counts
- `execution_error`: `47`
- `generation_failure`: `2`
- `output_contract_error`: `1`

### Task Examples
- `execution_error`:
  - pg_001: permission denied while trying to connect to the docker API at unix:///var/run/docker.sock
  - pg_002: permission denied while trying to connect to the docker API at unix:///var/run/docker.sock
  - pg_003: permission denied while trying to connect to the docker API at unix:///var/run/docker.sock
- `generation_failure`:
  - pg_037: Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.
  - pg_046: Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.
- `output_contract_error`:
  - pg_012: Falha de execução SQL. Último erro: candidate_1: contrato de resultado: recencia por grupo requer ao menos 3 colunas (grupo,data,valor).; repair_attempt_1: recência por indicador deve projetar k.name_kpi.. Revise joins, 

### Suggested Interventions
- `execution_error` (47): Investigar categoria e adicionar regra/few-shot especifico.
- `generation_failure` (2): Reduzir rigidez excessiva de guardrails e melhorar prompt de repair para gerar candidato valido.
- `output_contract_error` (1): Reforcar prompt/few-shot de shape/ordem/alias; validar contrato antes de aceitar SQL.

## Auto Taxonomy (2026-05-08 00:29:30Z)
- mode: `agent`
- total_tasks: `50`
- total_error_tasks: `33`
- execution_accuracy_pct: `36.0`

### Category Counts
- `wrong_result`: `29`
- `generation_failure`: `2`
- `execution_error`: `1`
- `output_contract_error`: `1`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_004: ex=0 without execution error
- `generation_failure`:
  - pg_037: Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.
  - pg_046: Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.
- `execution_error`:
  - pg_008: Falha de execução SQL. Último erro: candidate_1: pergunta por grupo com agregação requer GROUP BY ou estratégia equivalente; repair_attempt_1: pergunta por grupo com agregação requer GROUP BY ou estratégia equivalente. R
- `output_contract_error`:
  - pg_012: Falha de execução SQL. Último erro: candidate_1: contrato de resultado: recencia por grupo requer ao menos 3 colunas (grupo,data,valor).; repair_attempt_1: recência por indicador deve projetar k.name_kpi.. Revise joins, 

### Suggested Interventions
- `wrong_result` (29): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `generation_failure` (2): Reduzir rigidez excessiva de guardrails e melhorar prompt de repair para gerar candidato valido.
- `execution_error` (1): Investigar categoria e adicionar regra/few-shot especifico.
- `output_contract_error` (1): Reforcar prompt/few-shot de shape/ordem/alias; validar contrato antes de aceitar SQL.

## Auto Taxonomy (2026-05-08 00:54:10Z)
- mode: `agent`
- total_tasks: `50`
- total_error_tasks: `33`
- execution_accuracy_pct: `36.0`

### Category Counts
- `wrong_result`: `29`
- `generation_failure`: `2`
- `execution_error`: `1`
- `output_contract_error`: `1`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_004: ex=0 without execution error
- `generation_failure`:
  - pg_037: Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.
  - pg_046: Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.
- `execution_error`:
  - pg_008: Falha de execução SQL. Último erro: candidate_1: pergunta por grupo com agregação requer GROUP BY ou estratégia equivalente; repair_attempt_1: pergunta por grupo com agregação requer GROUP BY ou estratégia equivalente. R
- `output_contract_error`:
  - pg_012: Falha de execução SQL. Último erro: candidate_1: contrato de resultado: recencia por grupo requer ao menos 3 colunas (grupo,data,valor).; repair_attempt_1: recência por indicador deve projetar k.name_kpi.. Revise joins, 

### Suggested Interventions
- `wrong_result` (29): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `generation_failure` (2): Reduzir rigidez excessiva de guardrails e melhorar prompt de repair para gerar candidato valido.
- `execution_error` (1): Investigar categoria e adicionar regra/few-shot especifico.
- `output_contract_error` (1): Reforcar prompt/few-shot de shape/ordem/alias; validar contrato antes de aceitar SQL.

## Auto Taxonomy (2026-05-08 00:59:55Z)
- mode: `agent`
- total_tasks: `50`
- total_error_tasks: `33`
- execution_accuracy_pct: `36.0`

### Category Counts
- `wrong_result`: `29`
- `generation_failure`: `2`
- `execution_error`: `1`
- `output_contract_error`: `1`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_004: ex=0 without execution error
- `generation_failure`:
  - pg_037: Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.
  - pg_046: Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.
- `execution_error`:
  - pg_008: Falha de execução SQL. Último erro: candidate_1: pergunta por grupo com agregação requer GROUP BY ou estratégia equivalente; repair_attempt_1: pergunta por grupo com agregação requer GROUP BY ou estratégia equivalente. R
- `output_contract_error`:
  - pg_012: Falha de execução SQL. Último erro: candidate_1: contrato de resultado: recencia por grupo requer ao menos 3 colunas (grupo,data,valor).; repair_attempt_1: recência por indicador deve projetar k.name_kpi.. Revise joins, 

### Suggested Interventions
- `wrong_result` (29): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `generation_failure` (2): Reduzir rigidez excessiva de guardrails e melhorar prompt de repair para gerar candidato valido.
- `execution_error` (1): Investigar categoria e adicionar regra/few-shot especifico.
- `output_contract_error` (1): Reforcar prompt/few-shot de shape/ordem/alias; validar contrato antes de aceitar SQL.

## Runtime Event
- [2026-05-08 01:31:10Z] mode=`agent` task=`pg_001` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at sql_generator_ms: llama runner process no longer running: -1  (status code: 500)`

## Runtime Event
- [2026-05-08 01:31:10Z] mode=`agent` task=`pg_004` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at sql_generator_ms: llama runner process no longer running: -1  (status code: 500)`

## Runtime Event
- [2026-05-08 01:31:10Z] mode=`agent` task=`pg_001` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: llama runner process no longer running: -1  (status code: 500)`

## Runtime Event
- [2026-05-08 01:31:10Z] mode=`agent` task=`pg_004` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at sql_generator_ms: llama runner process no longer running: -1  (status code: 500)`

## Runtime Event
- [2026-05-08 01:31:10Z] mode=`agent` task=`pg_001` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at sql_generator_ms: llama runner process no longer running: -1  (status code: 500)`

## Runtime Event
- [2026-05-08 01:31:10Z] mode=`agent` task=`pg_001` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: llama runner process no longer running: -1  (status code: 500)`

## Runtime Event
- [2026-05-08 01:31:10Z] mode=`agent` task=`pg_001` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: llama runner process no longer running: -1  (status code: 500)`

## Runtime Event
- [2026-05-08 01:31:10Z] mode=`agent` task=`pg_001` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: llama runner process no longer running: -1  (status code: 500)`

## Runtime Event
- [2026-05-08 01:31:10Z] mode=`agent` task=`pg_001` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: llama runner process no longer running: -1  (status code: 500)`

## Runtime Event
- [2026-05-08 01:32:27Z] mode=`agent` task=`pg_043` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at sql_generator_ms: llama runner process no longer running: -1  (status code: 500)`

## Runtime Event
- [2026-05-08 01:32:27Z] mode=`agent` task=`pg_003` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at sql_generator_ms: llama runner process no longer running: -1  (status code: 500)`

## Runtime Event
- [2026-05-08 01:32:27Z] mode=`agent` task=`pg_003` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at sql_generator_ms: llama runner process no longer running: -1  (status code: 500)`

## Runtime Event
- [2026-05-08 01:32:27Z] mode=`agent` task=`pg_003` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: llama runner process no longer running: -1  (status code: 500)`

## Runtime Event
- [2026-05-08 01:32:27Z] mode=`agent` task=`pg_010` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: llama runner process no longer running: -1  (status code: 500)`

## Runtime Event
- [2026-05-08 01:32:27Z] mode=`agent` task=`pg_010` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: an error was encountered while running the model: unexpected EOF (status code: -1)`

## Runtime Event
- [2026-05-08 01:32:27Z] mode=`agent` task=`pg_003` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: llama runner process no longer running: -1  (status code: 500)`

## Runtime Event
- [2026-05-08 01:32:27Z] mode=`agent` task=`pg_003` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: llama runner process no longer running: -1  (status code: 500)`

## Runtime Event
- [2026-05-08 01:32:27Z] mode=`agent` task=`pg_003` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at sql_generator_ms: llama runner process no longer running: -1  (status code: 500)`

## Runtime Event
- [2026-05-08 01:32:27Z] mode=`agent` task=`pg_003` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: llama runner process no longer running: -1  (status code: 500)`

## Runtime Event
- [2026-05-08 01:32:50Z] mode=`agent` task=`pg_004` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at sql_generator_ms: llama runner process no longer running: -1  (status code: 500)`

## Runtime Event
- [2026-05-08 01:32:50Z] mode=`agent` task=`pg_044` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at sql_generator_ms: llama runner process no longer running: -1  (status code: 500)`

## Runtime Event
- [2026-05-08 01:32:50Z] mode=`agent` task=`pg_004` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at sql_generator_ms: llama runner process no longer running: -1  (status code: 500)`

## Runtime Event
- [2026-05-08 01:32:50Z] mode=`agent` task=`pg_009` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at sql_generator_ms: llama runner process no longer running: -1  (status code: 500)`

## Runtime Event
- [2026-05-08 01:32:50Z] mode=`agent` task=`pg_004` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at sql_generator_ms: llama runner process no longer running: -1  (status code: 500)`

## Runtime Event
- [2026-05-08 01:32:50Z] mode=`agent` task=`pg_012` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at sql_generator_ms: llama runner process no longer running: -1  (status code: 500)`

## Runtime Event
- [2026-05-08 01:32:50Z] mode=`agent` task=`pg_004` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at sql_generator_ms: an error was encountered while running the model: unexpected EOF (status code: -1)`

## Runtime Event
- [2026-05-08 01:32:50Z] mode=`agent` task=`pg_004` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at sql_generator_ms: llama runner process no longer running: -1  (status code: 500)`

## Runtime Event
- [2026-05-08 01:33:16Z] mode=`agent` task=`pg_005` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at sql_generator_ms: Server disconnected without sending a response.`

## Runtime Event
- [2026-05-08 01:33:16Z] mode=`agent` task=`pg_012` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: Server disconnected without sending a response.`

## Runtime Event
- [2026-05-08 01:33:16Z] mode=`agent` task=`pg_015` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at sql_generator_ms: peer closed connection without sending complete message body (incomplete chunked read)`

## Runtime Event
- [2026-05-08 01:33:17Z] mode=`agent` task=`pg_045` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: [Errno 111] Connection refused`

## Runtime Event
- [2026-05-08 01:33:18Z] mode=`agent` task=`pg_015` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: [Errno 111] Connection refused`

## Runtime Event
- [2026-05-08 01:33:18Z] mode=`agent` task=`pg_006` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: [Errno 111] Connection refused`

## Runtime Event
- [2026-05-08 01:33:18Z] mode=`agent` task=`pg_017` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: [Errno 111] Connection refused`

## Runtime Event
- [2026-05-08 01:33:18Z] mode=`agent` task=`pg_006` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: [Errno 111] Connection refused`

## Runtime Event
- [2026-05-08 01:33:18Z] mode=`agent` task=`pg_006` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: [Errno 111] Connection refused`

## Runtime Event
- [2026-05-08 01:33:18Z] mode=`agent` task=`pg_011` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: [Errno 111] Connection refused`

## Runtime Event
- [2026-05-08 01:33:18Z] mode=`agent` task=`pg_004` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: [Errno 111] Connection refused`

## Runtime Event
- [2026-05-08 01:33:18Z] mode=`agent` task=`pg_006` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: [Errno 111] Connection refused`

## Runtime Event
- [2026-05-08 01:33:18Z] mode=`agent` task=`pg_006` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: [Errno 111] Connection refused`

## Runtime Event
- [2026-05-08 01:33:18Z] mode=`agent` task=`pg_006` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: [Errno 111] Connection refused`

## Runtime Event
- [2026-05-08 01:33:18Z] mode=`agent` task=`pg_006` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: [Errno 111] Connection refused`

## Runtime Event
- [2026-05-08 01:33:19Z] mode=`agent` task=`pg_046` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: [Errno 111] Connection refused`

## Runtime Event
- [2026-05-08 01:33:20Z] mode=`agent` task=`pg_007` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: [Errno 111] Connection refused`

## Runtime Event
- [2026-05-08 01:33:20Z] mode=`agent` task=`pg_022` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: [Errno 111] Connection refused`

## Runtime Event
- [2026-05-08 01:33:20Z] mode=`agent` task=`pg_017` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: [Errno 111] Connection refused`

## Runtime Event
- [2026-05-08 01:33:20Z] mode=`agent` task=`pg_012` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: [Errno 111] Connection refused`

## Runtime Event
- [2026-05-08 01:33:20Z] mode=`agent` task=`pg_007` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: [Errno 111] Connection refused`

## Runtime Event
- [2026-05-08 01:33:20Z] mode=`agent` task=`pg_005` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: [Errno 111] Connection refused`

## Runtime Event
- [2026-05-08 01:33:20Z] mode=`agent` task=`pg_007` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: [Errno 111] Connection refused`

## Runtime Event
- [2026-05-08 01:33:20Z] mode=`agent` task=`pg_007` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: [Errno 111] Connection refused`

## Runtime Event
- [2026-05-08 01:33:20Z] mode=`agent` task=`pg_007` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: [Errno 111] Connection refused`

## Runtime Event
- [2026-05-08 01:33:20Z] mode=`agent` task=`pg_007` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: [Errno 111] Connection refused`

## Runtime Event
- [2026-05-08 01:33:20Z] mode=`agent` task=`pg_007` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: [Errno 111] Connection refused`

## Runtime Event
- [2026-05-08 01:33:21Z] mode=`agent` task=`pg_047` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: [Errno 111] Connection refused`

## Runtime Event
- [2026-05-08 01:33:22Z] mode=`agent` task=`pg_022` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: [Errno 111] Connection refused`

## Runtime Event
- [2026-05-08 01:33:22Z] mode=`agent` task=`pg_008` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: [Errno 111] Connection refused`

## Runtime Event
- [2026-05-08 01:33:22Z] mode=`agent` task=`pg_026` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: [Errno 111] Connection refused`

## Runtime Event
- [2026-05-08 01:33:22Z] mode=`agent` task=`pg_008` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: [Errno 111] Connection refused`

## Runtime Event
- [2026-05-08 01:33:22Z] mode=`agent` task=`pg_006` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: [Errno 111] Connection refused`

## Runtime Event
- [2026-05-08 01:33:22Z] mode=`agent` task=`pg_013` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: [Errno 111] Connection refused`

## Runtime Event
- [2026-05-08 01:33:22Z] mode=`agent` task=`pg_008` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: [Errno 111] Connection refused`

## Runtime Event
- [2026-05-08 01:33:22Z] mode=`agent` task=`pg_008` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: [Errno 111] Connection refused`

## Runtime Event
- [2026-05-08 01:33:22Z] mode=`agent` task=`pg_008` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: [Errno 111] Connection refused`

## Runtime Event
- [2026-05-08 01:33:22Z] mode=`agent` task=`pg_008` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: [Errno 111] Connection refused`

## Runtime Event
- [2026-05-08 01:33:22Z] mode=`agent` task=`pg_008` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: [Errno 111] Connection refused`

## Runtime Event
- [2026-05-08 01:33:23Z] mode=`agent` task=`pg_048` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: [Errno 111] Connection refused`

## Auto Taxonomy (2026-05-08 01:35:41Z)
- mode: `agent`
- total_tasks: `50`
- total_error_tasks: `37`
- execution_accuracy_pct: `36.0`

### Category Counts
- `wrong_result`: `24`
- `execution_error`: `11`
- `output_contract_error`: `1`
- `generation_failure`: `1`

### Task Examples
- `wrong_result`:
  - pg_002: ex=0 without execution error
  - pg_007: ex=0 without execution error
  - pg_010: ex=0 without execution error
- `execution_error`:
  - pg_001: LLM failure at planner_ms: llama runner process no longer running: -1  (status code: 500)
  - pg_004: LLM failure at planner_ms: [Errno 111] Connection refused
  - pg_005: LLM failure at planner_ms: [Errno 111] Connection refused
- `output_contract_error`:
  - pg_012: Falha de execução SQL. Último erro: candidate_1: contrato de resultado: recencia por grupo requer ao menos 3 colunas (grupo,data,valor).; repair_attempt_1: recência por indicador deve projetar k.name_kpi.. Revise joins, 
- `generation_failure`:
  - pg_037: Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.

### Suggested Interventions
- `wrong_result` (24): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `execution_error` (11): Investigar categoria e adicionar regra/few-shot especifico.
- `output_contract_error` (1): Reforcar prompt/few-shot de shape/ordem/alias; validar contrato antes de aceitar SQL.
- `generation_failure` (1): Reduzir rigidez excessiva de guardrails e melhorar prompt de repair para gerar candidato valido.

## Runtime Event
- [2026-05-08 01:38:37Z] mode=`agent` task=`pg_014` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: llama runner process no longer running: -1  (status code: 500)`

## Runtime Event
- [2026-05-08 01:38:37Z] mode=`agent` task=`pg_011` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: llama runner process no longer running: -1  (status code: 500)`

## Runtime Event
- [2026-05-08 01:38:37Z] mode=`agent` task=`pg_012` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at sql_generator_ms: llama runner process no longer running: -1  (status code: 500)`

## Runtime Event
- [2026-05-08 01:38:37Z] mode=`agent` task=`pg_019` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at sql_generator_ms: llama runner process no longer running: -1  (status code: 500)`

## Runtime Event
- [2026-05-08 01:38:37Z] mode=`agent` task=`pg_012` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: llama runner process no longer running: -1  (status code: 500)`

## Runtime Event
- [2026-05-08 01:38:37Z] mode=`agent` task=`pg_015` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at sql_generator_ms: an error was encountered while running the model: unexpected EOF (status code: -1)`

## Runtime Event
- [2026-05-08 01:38:37Z] mode=`agent` task=`pg_037` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: llama runner process no longer running: -1  (status code: 500)`

## Runtime Event
- [2026-05-08 01:39:02Z] mode=`agent` task=`pg_040` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at sql_generator_ms: an error was encountered while running the model: unexpected EOF (status code: -1)`

## Runtime Event
- [2026-05-08 01:39:02Z] mode=`agent` task=`pg_016` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at sql_generator_ms: llama runner process no longer running: -1  (status code: 500)`

## Runtime Event
- [2026-05-08 01:39:02Z] mode=`agent` task=`pg_015` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at sql_generator_ms: llama runner process no longer running: -1  (status code: 500)`

## Runtime Event
- [2026-05-08 01:39:02Z] mode=`agent` task=`pg_014` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at sql_generator_ms: llama runner process no longer running: -1  (status code: 500)`

## Runtime Event
- [2026-05-08 01:39:02Z] mode=`agent` task=`pg_037` success=`False` category=`execution_error` validated=`False` retry_count=`4` error=`LLM failure at planner_ms: llama runner process no longer running: -1  (status code: 500)`

## Runtime Event
- [2026-05-08 01:39:02Z] mode=`agent` task=`pg_014` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at sql_generator_ms: llama runner process no longer running: -1  (status code: 500)`

## Runtime Event
- [2026-05-08 01:39:41Z] mode=`agent` task=`pg_012` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-05-08 01:39:54Z] mode=`agent` task=`pg_014` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: Server disconnected without sending a response.`

## Runtime Event
- [2026-05-08 01:39:54Z] mode=`agent` task=`pg_016` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: Server disconnected without sending a response.`

## Runtime Event
- [2026-05-08 01:39:54Z] mode=`agent` task=`pg_013` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: Server disconnected without sending a response.`

## Runtime Event
- [2026-05-08 01:39:54Z] mode=`agent` task=`pg_012` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at sql_generator_ms: Server disconnected without sending a response.`

## Runtime Event
- [2026-05-08 01:39:54Z] mode=`agent` task=`pg_017` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: Server disconnected without sending a response.`

## Runtime Event
- [2026-05-08 01:39:54Z] mode=`agent` task=`pg_021` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: Server disconnected without sending a response.`

## Runtime Event
- [2026-05-08 01:39:54Z] mode=`agent` task=`pg_016` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: Server disconnected without sending a response.`

## Runtime Event
- [2026-05-08 01:39:54Z] mode=`agent` task=`pg_016` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: peer closed connection without sending complete message body (incomplete chunked read)`

## Runtime Event
- [2026-05-08 01:39:54Z] mode=`agent` task=`pg_040` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: [Errno 111] Connection refused`

## Runtime Event
- [2026-05-08 01:39:55Z] mode=`agent` task=`pg_014` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: [Errno 111] Connection refused`

## Runtime Event
- [2026-05-08 01:39:55Z] mode=`agent` task=`pg_013` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: [Errno 111] Connection refused`

## Runtime Event
- [2026-05-08 01:39:55Z] mode=`agent` task=`pg_015` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: [Errno 111] Connection refused`

## Runtime Event
- [2026-05-08 01:39:55Z] mode=`agent` task=`pg_022` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: [Errno 111] Connection refused`

## Runtime Event
- [2026-05-08 01:39:55Z] mode=`agent` task=`pg_018` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: [Errno 111] Connection refused`

## Runtime Event
- [2026-05-08 01:39:55Z] mode=`agent` task=`pg_017` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: [Errno 111] Connection refused`

## Runtime Event
- [2026-05-08 01:39:55Z] mode=`agent` task=`pg_017` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: [Errno 111] Connection refused`

## Runtime Event
- [2026-05-08 01:39:55Z] mode=`agent` task=`pg_017` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: [Errno 111] Connection refused`

## Runtime Event
- [2026-05-08 01:39:56Z] mode=`agent` task=`pg_015` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: [Errno 111] Connection refused`

## Runtime Event
- [2026-05-08 01:39:56Z] mode=`agent` task=`pg_047` success=`False` category=`execution_error` validated=`False` retry_count=`3` error=`LLM failure at planner_ms: [Errno 111] Connection refused`

## Runtime Event
- [2026-05-08 01:46:59Z] mode=`agent` task=`pg_008` success=`False` category=`execution_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: pergunta por grupo com agregação requer GROUP BY ou estratégia equivalente; repair_attempt_1: pergunta por grupo com agregação requer GROUP BY ou estratégia equivalente. Revise joins, nomes d`

## Runtime Event
- [2026-05-08 01:48:42Z] mode=`agent` task=`pg_012` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-05-08 01:51:19Z] mode=`agent` task=`pg_021` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Auto Taxonomy (2026-05-08 01:56:00Z)
- mode: `agent`
- total_tasks: `50`
- total_error_tasks: `35`
- execution_accuracy_pct: `36.0`

### Category Counts
- `wrong_result`: `26`
- `execution_error`: `7`
- `generation_failure`: `2`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_007: ex=0 without execution error
- `execution_error`:
  - pg_008: Falha de execução SQL. Último erro: candidate_1: pergunta por grupo com agregação requer GROUP BY ou estratégia equivalente; repair_attempt_1: pergunta por grupo com agregação requer GROUP BY ou estratégia equivalente. R
  - pg_043: LLM failure at sql_generator_ms: llama runner process no longer running: -1  (status code: 500)
  - pg_044: LLM failure at sql_generator_ms: llama runner process no longer running: -1  (status code: 500)
- `generation_failure`:
  - pg_012: Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.
  - pg_021: Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.

### Suggested Interventions
- `wrong_result` (26): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `execution_error` (7): Investigar categoria e adicionar regra/few-shot especifico.
- `generation_failure` (2): Reduzir rigidez excessiva de guardrails e melhorar prompt de repair para gerar candidato valido.

## Runtime Event
- [2026-05-08 01:57:23Z] mode=`agent` task=`pg_046` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Auto Taxonomy (2026-05-08 01:58:29Z)
- mode: `agent`
- total_tasks: `50`
- total_error_tasks: `33`
- execution_accuracy_pct: `36.0`

### Category Counts
- `wrong_result`: `29`
- `generation_failure`: `3`
- `execution_error`: `1`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_007: ex=0 without execution error
- `generation_failure`:
  - pg_012: Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.
  - pg_021: Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.
  - pg_046: Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.
- `execution_error`:
  - pg_008: Falha de execução SQL. Último erro: candidate_1: pergunta por grupo com agregação requer GROUP BY ou estratégia equivalente; repair_attempt_1: pergunta por grupo com agregação requer GROUP BY ou estratégia equivalente. R

### Suggested Interventions
- `wrong_result` (29): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `generation_failure` (3): Reduzir rigidez excessiva de guardrails e melhorar prompt de repair para gerar candidato valido.
- `execution_error` (1): Investigar categoria e adicionar regra/few-shot especifico.

## Runtime Event
- [2026-05-08 02:03:01Z] mode=`agent` task=`pg_008` success=`False` category=`execution_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: pergunta por grupo com agregação requer GROUP BY ou estratégia equivalente; repair_attempt_1: pergunta por grupo com agregação requer GROUP BY ou estratégia equivalente. Revise joins, nomes d`

## Auto Taxonomy (2026-05-08 02:12:59Z)
- mode: `agent`
- total_tasks: `50`
- total_error_tasks: `36`
- execution_accuracy_pct: `28.0`

### Category Counts
- `wrong_result`: `35`
- `execution_error`: `1`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_005: ex=0 without execution error
- `execution_error`:
  - pg_008: Falha de execução SQL. Último erro: candidate_1: pergunta por grupo com agregação requer GROUP BY ou estratégia equivalente; repair_attempt_1: pergunta por grupo com agregação requer GROUP BY ou estratégia equivalente. R

### Suggested Interventions
- `wrong_result` (35): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `execution_error` (1): Investigar categoria e adicionar regra/few-shot especifico.

## Runtime Event
- [2026-05-08 02:22:10Z] mode=`agent` task=`pg_008` success=`False` category=`execution_error` validated=`False` retry_count=`5` error=`Falha de execução SQL. Último erro: candidate_1: pergunta por grupo com agregação requer GROUP BY ou estratégia equivalente; repair_attempt_1: pergunta por grupo com agregação requer GROUP BY ou estratégia equivalente. Revise joins, nomes d`

## Runtime Event
- [2026-05-08 02:23:53Z] mode=`agent` task=`pg_012` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-05-08 02:26:31Z] mode=`agent` task=`pg_021` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Auto Taxonomy (2026-05-08 02:28:54Z)
- mode: `agent`
- total_tasks: `50`
- total_error_tasks: `33`
- execution_accuracy_pct: `36.0`

### Category Counts
- `wrong_result`: `30`
- `generation_failure`: `2`
- `execution_error`: `1`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_007: ex=0 without execution error
- `generation_failure`:
  - pg_012: Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.
  - pg_021: Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.
- `execution_error`:
  - pg_008: Falha de execução SQL. Último erro: candidate_1: pergunta por grupo com agregação requer GROUP BY ou estratégia equivalente; repair_attempt_1: pergunta por grupo com agregação requer GROUP BY ou estratégia equivalente. R

### Suggested Interventions
- `wrong_result` (30): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `generation_failure` (2): Reduzir rigidez excessiva de guardrails e melhorar prompt de repair para gerar candidato valido.
- `execution_error` (1): Investigar categoria e adicionar regra/few-shot especifico.

## Auto Taxonomy (2026-05-08 17:35:44Z)
- mode: `few-shot`
- total_tasks: `5`
- total_error_tasks: `4`
- execution_accuracy_pct: `20.0`

### Category Counts
- `wrong_result`: `2`
- `schema_grounding_error`: `2`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_046: ex=0 without execution error
- `schema_grounding_error`:
  - pg_008: psql:<stdin>:7: ERROR:  column m.measurement_date does not exist
LINE 3:   COUNT(DISTINCT DATE(m.measurement_date)) AS quantidade_dia...
                              ^
  - pg_021: psql:<stdin>:14: ERROR:  column m.created_at does not exist
LINE 8:   m.created_at AS data_criacao
          ^

### Suggested Interventions
- `wrong_result` (2): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `schema_grounding_error` (2): Aumentar grounding de schema e mapeamentos KPI; reforcar colunas permitidas.

## Runtime Event
- [2026-05-08 17:51:56Z] mode=`agent` task=`pg_032` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-05-08 17:52:55Z] mode=`agent` task=`pg_033` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-05-08 17:56:12Z] mode=`agent` task=`pg_042` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-05-08 17:57:10Z] mode=`agent` task=`pg_044` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-05-08 17:58:25Z] mode=`agent` task=`pg_047` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Auto Taxonomy (2026-05-08 17:59:36Z)
- mode: `zero-shot`
- total_tasks: `50`
- total_error_tasks: `41`
- execution_accuracy_pct: `18.0`

### Category Counts
- `wrong_result`: `41`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_003: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (41): Reforcar exemplos de logica de negocio e ordenacao deterministica.

## Auto Taxonomy (2026-05-08 17:59:49Z)
- mode: `few-shot`
- total_tasks: `50`
- total_error_tasks: `25`
- execution_accuracy_pct: `50.0`

### Category Counts
- `wrong_result`: `22`
- `schema_grounding_error`: `3`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_007: ex=0 without execution error
- `schema_grounding_error`:
  - pg_008: psql:<stdin>:7: ERROR:  column m.measurement_date does not exist
LINE 3:   COUNT(DISTINCT DATE(m.measurement_date)) AS quantidade_dia...
                              ^
  - pg_021: psql:<stdin>:14: ERROR:  column m.created_at does not exist
LINE 8:   m.created_at AS data_criacao
          ^
  - pg_033: psql:<stdin>:11: ERROR:  column m.date does not exist
LINE 3:   COUNT(DISTINCT m.date) AS dias_distintos
                         ^
HINT:  Perhaps you meant to reference the column "f.name" or the column "l.name".

### Suggested Interventions
- `wrong_result` (22): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `schema_grounding_error` (3): Aumentar grounding de schema e mapeamentos KPI; reforcar colunas permitidas.

## Auto Taxonomy (2026-05-08 18:01:17Z)
- mode: `agent`
- total_tasks: `50`
- total_error_tasks: `34`
- execution_accuracy_pct: `32.0`

### Category Counts
- `wrong_result`: `29`
- `missing_prediction`: `5`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_005: ex=0 without execution error
- `missing_prediction`:
  - pg_032: missing prediction artifact
  - pg_033: missing prediction artifact
  - pg_042: missing prediction artifact

### Suggested Interventions
- `wrong_result` (29): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (5): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Runtime Event
- [2026-05-08 18:14:25Z] mode=`agent` task=`pg_032` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-05-08 18:15:22Z] mode=`agent` task=`pg_033` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-05-08 18:18:37Z] mode=`agent` task=`pg_042` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-05-08 18:19:35Z] mode=`agent` task=`pg_044` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Runtime Event
- [2026-05-08 18:20:50Z] mode=`agent` task=`pg_047` success=`False` category=`generation_failure` validated=`False` retry_count=`5` error=`Falha de execução SQL: nenhum candidato válido foi gerado após 5 tentativas.`

## Auto Taxonomy (2026-05-08 18:22:01Z)
- mode: `agent`
- total_tasks: `50`
- total_error_tasks: `34`
- execution_accuracy_pct: `32.0`

### Category Counts
- `wrong_result`: `29`
- `missing_prediction`: `5`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_005: ex=0 without execution error
- `missing_prediction`:
  - pg_032: missing prediction artifact
  - pg_033: missing prediction artifact
  - pg_042: missing prediction artifact

### Suggested Interventions
- `wrong_result` (29): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `missing_prediction` (5): Garantir isolamento por output-dir para evitar mistura de artefatos.

## Auto Taxonomy (2026-05-08 18:39:35Z)
- mode: `agent`
- total_tasks: `50`
- total_error_tasks: `32`
- execution_accuracy_pct: `36.0`

### Category Counts
- `wrong_result`: `31`
- `schema_grounding_error`: `1`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_005: ex=0 without execution error
- `schema_grounding_error`:
  - pg_033: psql:<stdin>:11: ERROR:  column m.date does not exist
LINE 3:   COUNT(DISTINCT m.date) AS dias_distintos
                         ^
HINT:  Perhaps you meant to reference the column "f.name" or the column "l.name".

### Suggested Interventions
- `wrong_result` (31): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `schema_grounding_error` (1): Aumentar grounding de schema e mapeamentos KPI; reforcar colunas permitidas.

## Auto Taxonomy (2026-05-08 19:02:28Z)
- mode: `agent`
- total_tasks: `50`
- total_error_tasks: `32`
- execution_accuracy_pct: `36.0`

### Category Counts
- `wrong_result`: `31`
- `schema_grounding_error`: `1`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_005: ex=0 without execution error
- `schema_grounding_error`:
  - pg_033: psql:<stdin>:11: ERROR:  column m.date does not exist
LINE 3:   COUNT(DISTINCT m.date) AS dias_distintos
                         ^
HINT:  Perhaps you meant to reference the column "f.name" or the column "l.name".

### Suggested Interventions
- `wrong_result` (31): Reforcar exemplos de logica de negocio e ordenacao deterministica.
- `schema_grounding_error` (1): Aumentar grounding de schema e mapeamentos KPI; reforcar colunas permitidas.

## Auto Taxonomy (2026-05-08 19:19:22Z)
- mode: `agent`
- total_tasks: `50`
- total_error_tasks: `30`
- execution_accuracy_pct: `40.0`

### Category Counts
- `wrong_result`: `30`

### Task Examples
- `wrong_result`:
  - pg_001: ex=0 without execution error
  - pg_002: ex=0 without execution error
  - pg_005: ex=0 without execution error

### Suggested Interventions
- `wrong_result` (30): Reforcar exemplos de logica de negocio e ordenacao deterministica.
