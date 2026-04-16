---
name: postgres-spider2-replication
description: Use when the user wants to reproduce a Spider 2.0-style evaluation on a PostgreSQL database. This skill helps define benchmark tasks, capture schema and documentation context, build gold outputs, run execution-based evaluation, and report Spider 2.0-like metrics such as execution accuracy and success rate.
---

# Postgres Spider2 Replication

Use this skill to turn a real PostgreSQL database into a benchmark inspired by Spider 2.0.

For scientific work, prefer reusing the upstream Spider2 implementation details whenever possible instead of reimplementing them from memory.

## Project profile for `meu-Spider2`

For this project, assume these constraints unless the user explicitly changes them:

- database backend: `PostgreSQL` only
- primary model: `ministral-3:14b` via local `Ollama`
- evaluation priority: `lite` mode first
- model comparison strategy: keep the same evaluator and swap models later only if the user wants
- `agent` mode is optional and should only be built when the repository contains real codebase-level tasks, docs, or multi-step artifact generation requirements

Do not repeatedly treat the lack of BigQuery, Snowflake, or the paper's original model lineup as blockers in this project. Those are accepted project deviations.

This skill supports two modes:

- `lite` mode: traditional text-to-SQL evaluation
- `agent` mode: repository-aware multi-step task evaluation

Read [references/benchmark-design.md](references/benchmark-design.md) first.
Then read [references/reproducibility-protocol.md](references/reproducibility-protocol.md).

## Pick the mode

Choose `lite` when:

- the goal is to test SQL generation
- the user has a database plus business questions
- there is no real codebase to edit

Choose `agent` when:

- the task requires navigating a repo, docs, or SQL project files
- the model must perform multiple steps
- success depends on a final artifact, not just one SQL query

Default to `lite` unless the user explicitly wants codebase-level evaluation.

For `meu-Spider2`, default to `lite` even more strongly:

- build and stabilize the SQL-generation benchmark first
- only introduce `agent` mode after there is a concrete repository-aware task set to evaluate

## Reproducibility standard

If the user asks to "replicate the experiment", treat that as a high bar:

- preserve the same metric family used in Spider 2.0
- preserve execution-based evaluation
- preserve the prompt and action-space style when using agent mode
- preserve run metadata such as model name, temperature, timeout, context policy, and max steps
- preserve a frozen database snapshot
- preserve per-task gold outputs and per-task evaluator configuration

If exact equivalence is impossible because the source benchmark assets differ from the user's Postgres environment, say so explicitly and aim for:

- identical evaluation philosophy
- maximally faithful implementation details
- auditable deviations written to a manifest

For `meu-Spider2`, the accepted deviations are already:

- PostgreSQL-only benchmark
- local Ollama inference
- `ministral-3:14b` as the baseline model
- optional later model swaps without changing evaluator semantics

## Inputs to collect

For any mode, gather:

- PostgreSQL connection details or an existing local access path
- the schemas and tables in scope
- 20 to 50 realistic business questions for a first benchmark pass
- any domain documentation needed to answer those questions

If the user does not yet have questions, create them from:

- dashboards
- recurring analyst requests
- tickets
- reports
- dbt models or SQL notebooks

For `meu-Spider2`, do not wait for a second database or second model before building the benchmark.

## Build the benchmark

Follow this sequence:

1. Inventory the database.
2. Export schema metadata for the selected tables.
3. Draft benchmark questions in natural language.
4. Produce a gold answer for each task:
   - `lite`: gold SQL and executed gold result
   - `agent`: expected final artifact plus a task-specific evaluator
5. Store examples in a structured dataset file.
6. Run model predictions.
7. Execute evaluation scripts.
8. Report aggregate metrics and per-task failures.

For a scientific reproduction, also create:

9. `benchmark/run_manifest.json`
10. `benchmark/deviations.md`

## Required artifacts

Create a benchmark workspace with at least:

- `benchmark/tasks.jsonl`
- `benchmark/gold/`
- `benchmark/predictions/`
- `benchmark/eval/`
- `benchmark/results/`
- `benchmark/run_manifest.json`
- `benchmark/deviations.md`

Use [references/task-schema.md](references/task-schema.md) for the task file shape.

## Evaluation rules

For `lite` mode:

- execute predicted SQL against PostgreSQL
- compare the result to the gold result
- prefer execution-based comparison over string matching
- normalize row order unless the task explicitly requires ordered output
- normalize nulls, numeric formatting, timestamps, and booleans
- report `EX` as solved tasks divided by total tasks
- reuse the Spider2 comparison behavior for table matching whenever possible

For `agent` mode:

- validate the final artifact the model produced
- allow task-specific evaluators for text, table, file, or DB state
- report `SR` as successfully completed tasks divided by total tasks
- preserve the same prompt and action protocol style used by Spider-Agent where feasible

For `meu-Spider2`, skip `agent` mode unless there is a concrete repository-aware task definition.

Read [references/evaluation-rules.md](references/evaluation-rules.md) before implementing evaluators.
Read [references/upstream-mapping.md](references/upstream-mapping.md) before writing any runner.

## Good task design

A good first benchmark should:

- mix easy, medium, and hard tasks
- avoid synthetic toy questions
- reflect real business ambiguity only when the expected answer is still testable
- include joins, aggregations, filtering, date logic, and multi-step reasoning
- include some Postgres-specific features only if they matter in your environment

Avoid:

- tasks with unstable answers
- tasks depending on changing production data unless using a snapshot
- tasks whose expected output is not objectively checkable

## Difficulty buckets

Approximate Spider 2.0-style difficulty using gold SQL length:

- `easy`: fewer than 80 whitespace tokens
- `medium`: 80 to 159
- `hard`: 160 or more

Use this only as a rough reporting dimension, not as a guarantee of real difficulty.

## Workflow when asked to run the experiment

1. Inspect the available Postgres schemas and confirm the data source is stable.
2. Freeze the experimental environment and write `run_manifest.json`.
3. Create or validate the benchmark task set.
4. Materialize gold outputs.
5. Run the target model or prompting method.
6. Evaluate predictions by execution.
7. Summarize:
   - overall metric
   - score by difficulty
   - common failure categories

Before claiming reproducibility, verify:

- the database snapshot hash or dump identifier is recorded
- task IDs are stable
- evaluator parameters are versioned
- prompt template source is versioned
- every deviation from upstream Spider2 is documented

## Failure analysis categories

Use these categories when reviewing errors:

- wrong schema linking
- wrong join
- wrong filter condition
- wrong aggregation or calculation
- wrong date logic
- PostgreSQL syntax or dialect error
- result formatting mismatch
- incomplete multi-step reasoning

## Templates

Use these files as scaffolds:

- [references/task-schema.md](references/task-schema.md)
- [references/evaluation-rules.md](references/evaluation-rules.md)
- [references/reproducibility-protocol.md](references/reproducibility-protocol.md)
- [references/upstream-mapping.md](references/upstream-mapping.md)
- [assets/tasks.example.jsonl](assets/tasks.example.jsonl)
- [assets/run_manifest.example.json](assets/run_manifest.example.json)

## Deliverables

When the user asks to set this up, produce:

- a benchmark folder structure
- the task dataset
- evaluator scripts
- a run command or runner script
- a run manifest
- a deviations log
- a concise results report

If access to the database is blocked, stop after generating the benchmark scaffolding and clearly mark what still needs live DB execution.
