# Error Analysis: `ministral-3:14b`

Source run:

- `results/run_100_001/per_task.jsonl`

## Summary

- total tasks: `100`
- solved: `1`
- `EX`: `0.0100`

## Error categories

- `hallucinated_relation`: `90`
- `hallucinated_column`: `7`
- `wrong_result`: `2`

## Interpretation

The dominant failure mode is not advanced reasoning. It is schema grounding.

The model repeatedly invents relation names that feel semantically natural in Portuguese, such as:

- `indicadores`
- `dados_complementares`
- `lotes`
- `kpis`
- `producao`
- `consumo`
- `fazenda_parousia_lotes`

But the real schema uses:

- `farm`
- `lote`
- `kpi`
- `measure`
- `dado_complementar`

This means the highest-leverage intervention is better schema and business-term grounding.

## Consequence for benchmark design

If we increase task complexity before fixing grounding, performance will likely get worse.

The right next step is:

1. pass schema context explicitly
2. pass KPI dictionary context explicitly
3. add naming constraints
4. add a few grounded examples
5. rerun the same benchmark before changing the model

## Examples

Hallucinated relation:

- `pg_003`: `relation "indicadores" does not exist`
- `pg_006`: `relation "dados_complementares" does not exist`
- `pg_007`: `relation "lotes" does not exist`
- `pg_035`: `relation "producao" does not exist`
- `pg_071`: `relation "fazenda_parousia_lotes" does not exist`

Hallucinated column:

- `pg_005`: `column "date" does not exist`
- `pg_010`: `column "lote" does not exist`
- `pg_095`: `column "valor" does not exist`

Wrong result with valid SQL:

- `pg_002`
- `pg_004`
