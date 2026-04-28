# Error Analysis (Legacy Filename)

This file name is kept for backward compatibility with old allowlists.
Current model analysis is maintained at:

- `context/error_analysis_qwen2_5_coder_14b.md`

## Migration note

- Previous content here was about `ministral-3:14b`.
- Current active model in this project is `qwen2.5-coder:14b`.
- Use the new file above for current error patterns and interventions.

## Quick current summary (`qwen2.5-coder:14b`)

- `zero-shot`: `EX 0.00%`
- `few-shot`: `EX 20.00%`
- `agent`: `EX 40.00%`

Dominant failure mode in `agent` is output contract mismatch, not SQL execution:

- wrong projection shape/column order
- missing final aggregate behavior for scalar questions
- missing deterministic ordering
- date bucket type mismatch (`timestamp` vs `date`)
