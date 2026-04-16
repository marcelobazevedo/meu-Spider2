# Reproducibility Protocol

This skill should treat Spider 2.0 replication as a protocol, not just as a benchmark idea.

## First principle

Do not claim "identical reproduction" unless all of the following are true:

- same task setting type
- same evaluation rule family
- same prompt family
- same action space family
- same execution environment assumptions
- same or faithfully adapted comparison logic
- frozen input data

If any item differs, call the result:

- `faithful adaptation`
- `Postgres port`
- or `Spider 2.0-style benchmark`

For `meu-Spider2`, the expected label is:

- `Spider 2.0-lite-style PostgreSQL benchmark`

unless and until real `agent` tasks are added.

## Freeze the experiment

Create `benchmark/run_manifest.json` with:

- benchmark name
- benchmark mode
- source repository commit or local snapshot description
- model name
- provider
- model version string if known
- temperature
- max steps
- timeout
- context truncation policy
- prompt template source path
- evaluator source path
- database snapshot identifier
- task file hash
- prediction directory
- evaluation timestamp

## Reuse exact behavior where possible

Prefer reusing these upstream artifacts instead of rewriting them:

- `spider2-lite/evaluation_suite/evaluate.py`
- `spider2-lite/evaluation_suite/evaluate_utils.py`
- `spider2-snow/evaluation_suite/evaluate.py`
- `spider2-snow/evaluation_suite/evaluate_utils.py`
- `spider2-dbt/evaluation_suite/evaluate.py`
- `spider2-dbt/evaluation_suite/eval_utils.py`
- `methods/spider-agent-dbt/spider_agent/agent/prompts.py`

When porting to Postgres, keep the evaluator semantics stable and only swap the database execution layer.

## Experimental settings to preserve

From the paper and repository, preserve these if applicable:

- execution-based evaluation
- `EX` for SQL generation tasks
- `SR` for agent tasks
- SQL difficulty buckets based on gold SQL token length
- temperature `0.0`
- explicit timeout behavior
- multi-step agent loop with `Thought:` and `Action:`
- per-task gold result storage

For `meu-Spider2`, preserve these project choices:

- PostgreSQL as the only DB backend
- Ollama as the inference backend
- `ministral-3:14b` as the default baseline model
- ability to swap models later without changing evaluator semantics

## Required audit trail

Write `benchmark/deviations.md` and record every difference from Spider 2.0, including:

- PostgreSQL replacing BigQuery, Snowflake, SQLite, DuckDB, or ClickHouse
- different schemas or domain docs
- custom prompt wording
- custom action names
- custom comparison logic
- any changed tolerance or ordering rules
- any changed timeout or retry policy

## Validation gate

Before reporting results, check:

- rerunning evaluation without regenerating predictions gives identical scores
- evaluator version and manifest are saved
- all gold outputs exist
- all predictions are linked to task IDs
- failed tasks include an execution or evaluator trace
