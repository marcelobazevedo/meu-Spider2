# Benchmark Design

This skill recreates the logic of Spider 2.0 without requiring the original benchmark assets.

## Lite mode

Use this when the output should be a SQL query. Each example should include:

- `question`
- `db_context`
- `optional_docs`
- `gold_sql`
- `gold_result`
- `difficulty`

Recommended evaluation:

- run `gold_sql` once and persist the expected result
- run predicted SQL
- compare result sets after normalization

## Agent mode

Use this when the task resembles real analytics engineering work. Each example should include:

- `question`
- `repo_context`
- `db_context`
- `docs_context`
- `expected_final_artifact`
- `evaluation_script`

Recommended evaluation:

- run the agent in a sandboxed task directory
- inspect the final output artifact
- return pass or fail with an explanation

## Dataset sizing

Practical starting points:

- pilot: 20 tasks
- useful internal benchmark: 50 tasks
- robust recurring benchmark: 100+ tasks

## Data stability

Prefer one of:

- a restored snapshot
- a readonly staging database
- a repeatable local dump

Avoid benchmarking on rapidly changing production data unless each task includes a frozen evaluation snapshot date.
