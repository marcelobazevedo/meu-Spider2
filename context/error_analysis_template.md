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
