# Upstream Mapping

Use this file to map Spider 2.0 implementation pieces to a Postgres adaptation.

## Paper-level constructs

- `Spider 2.0` complete task maps to `agent` mode
- `Spider 2.0-lite` and `Spider 2.0-snow` map to `lite` mode
- `EX` means execution-based SQL correctness
- `SR` means task completion success

## Local repository mapping

Use these source files as the canonical implementation references:

- SQL evaluation:
  - `/home/marcelo/Development/Spider2/spider2-lite/evaluation_suite/evaluate.py`
  - `/home/marcelo/Development/Spider2/spider2-lite/evaluation_suite/evaluate_utils.py`
  - `/home/marcelo/Development/Spider2/spider2-snow/evaluation_suite/evaluate.py`
  - `/home/marcelo/Development/Spider2/spider2-snow/evaluation_suite/evaluate_utils.py`
- Agent evaluation:
  - `/home/marcelo/Development/Spider2/spider2-dbt/evaluation_suite/evaluate.py`
  - `/home/marcelo/Development/Spider2/spider2-dbt/evaluation_suite/eval_utils.py`
- Agent prompting:
  - `/home/marcelo/Development/Spider2/methods/spider-agent-dbt/spider_agent/agent/prompts.py`

## Exact behaviors worth preserving

Preserve these evaluator behaviors unless you intentionally document a deviation:

- numeric comparison tolerance of `1e-2` in pandas-table comparison
- focused table matching using selected columns when needed
- optional order-insensitive comparison
- answer-type-specific evaluation for strings, numbers, tables, files, or database artifacts

Preserve these runner settings when applicable:

- temperature `0.0`
- explicit timeout per query or per task
- task-by-task score of `0` or `1`

## Postgres adaptation rule

When adapting to Postgres:

- replace only the query execution backend
- keep task schema and evaluator semantics stable
- keep metric formulas unchanged
- do not simplify evaluation to SQL string equality

## Preferred implementation strategy

1. Copy the closest upstream evaluation suite into a new benchmark folder.
2. Replace warehouse-specific execution helpers with Postgres execution helpers.
3. Keep comparison functions unchanged unless they depend on warehouse internals.
4. Add a manifest and deviation log.
5. Validate on a small pilot set before scaling up.
