# Evaluation Rules

## Lite mode

Preferred comparison order:

1. Execute gold SQL and predicted SQL.
2. Convert both outputs to a normalized tabular form.
3. Normalize:
   - row order, unless ordered output is explicitly required
   - column names, when aliases are non-essential
   - null spellings
   - numeric precision
   - timestamp formatting and timezone representation
4. Compare required columns and values.

Use exact equality when the task is crisp and deterministic.

Use focused evaluation when:

- the question does not force all returned columns
- extra harmless columns may appear
- only key business columns should determine correctness

For maximum faithfulness to Spider2, preserve the comparison semantics from the upstream evaluation utilities:

- per-task binary score
- numeric tolerance near `1e-2`
- optional focused comparison on selected columns
- optional ignore-order behavior

If you change any of these, document the change in `benchmark/deviations.md`.

## Agent mode

Write one evaluator per task when necessary. The evaluator should:

- inspect the final file, table, or textual answer
- return pass or fail
- explain the first important mismatch

## Reporting

At minimum, report:

- total tasks
- solved tasks
- `EX` or `SR`
- score by difficulty
- per-task failure reason
- manifest path
- evaluator version or source file hash

Recommended extra reporting:

- score by schema
- score by tag
- most common error category
