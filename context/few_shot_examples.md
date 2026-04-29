# Few-Shot Examples

These examples are grounded in the base schema only (`measure`, `farm`, `lote`, `kpi`, `dado_complementar`, `measure_event_history`).
Note: `is_backfill` is derived from `measure_event_history.payload` (JSON), not from a direct column in `measure`.

Critical normalization rules for KPI filters (`k.name_kpi`):
- "volume produzido" -> `Producao`
- "ingestão"/"consumo total" -> `Consumo`
- "consumo por animal" -> `consumo_medio`
- "faturamento com leite"/"receita do leite" -> `Receita do Leite`
- "venda do litro"/"preço do leite" -> `preco_leite`

Never use semantic aliases as literal KPI names:
- invalid: `Volume Produzido`, `Ingestao`, `Ingestão`, `Faturamento com Leite`, `Venda do Litro`
- valid: use exact real names from the mapping above.

Farm default rule for this benchmark:
- if the question does not explicitly provide another farm, use `f.name = 'Parousia'`.

## Example 1

Question:

`Mostre os valores diários de produção do Lote B da fazenda Parousia entre 1 e 5 de fevereiro de 2026.`

SQL:

```sql
SELECT
  m.date_record AS data,
  m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote B'
  AND k.name_kpi = 'Producao'
  AND m.date_record BETWEEN DATE '2026-02-01' AND DATE '2026-02-05'
ORDER BY m.date_record;
```

## Example 2

Question:

`Qual foi a média de consumo do Lote C da fazenda Parousia em fevereiro de 2026?`

SQL:

```sql
SELECT
  AVG(m.value) AS valor_medio
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote C'
  AND k.name_kpi = 'Consumo'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01';
```

## Example 3

Question:

`Mostre o valor mais recente de preço do leite de cada lote da fazenda Parousia.`

SQL:

```sql
SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.date_record AS data,
  m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'preco_leite'
ORDER BY l.id, m.date_record DESC;
```

## Example 4

Question:

`Qual lote teve o maior valor de receita do leite em fevereiro de 2026 na fazenda Parousia?`

SQL:

```sql
SELECT
  l.name AS lote,
  m.date_record AS data,
  m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Receita do Leite'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
ORDER BY m.value DESC, m.date_record DESC
LIMIT 1;
```

## Example 5

Question:

`Quantos registros existem por atributo na tabela de indicadores complementares?`

SQL:

```sql
SELECT
  d.atributo AS indicador,
  COUNT(*) AS quantidade
FROM public.dado_complementar d
GROUP BY d.atributo
ORDER BY d.atributo;
```

## Example 6

Question:

`Mostre os valores dos indicadores complementares na data mais recente disponível.`

SQL:

```sql
SELECT
  d.atributo AS indicador,
  d.data_ref AS data,
  d.value AS valor
FROM public.dado_complementar d
WHERE d.data_ref = (
  SELECT MAX(x.data_ref)
  FROM public.dado_complementar x
)
ORDER BY d.atributo;
```

## Example 7

Question:

`Qual foi a média da nota de qualidade da produção por lote na fazenda Parousia em fevereiro de 2026?`

SQL:

```sql
SELECT
  l.name AS lote,
  ROUND(AVG(eh.quality_score)::numeric, 4) AS media_qualidade
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
LEFT JOIN LATERAL (
  SELECT (meh.payload->>'quality_score')::numeric AS quality_score
  FROM public.measure_event_history meh
  WHERE meh.measure_id = m.id
  ORDER BY meh.event_at DESC
  LIMIT 1
) eh ON TRUE
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
  AND eh.quality_score IS NOT NULL
GROUP BY l.name
ORDER BY l.name;
```

## Example 8

Question:

`Quantas medições de Feed Cost estão marcadas como recomposição de histórico por lote na fazenda Parousia?`

SQL:

```sql
SELECT
  l.name AS lote,
  COUNT(*) AS quantidade
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
LEFT JOIN LATERAL (
  SELECT COALESCE((meh.payload->>'is_backfill')::boolean, false) AS is_backfill
  FROM public.measure_event_history meh
  WHERE meh.measure_id = m.id
  ORDER BY meh.event_at DESC
  LIMIT 1
) eh ON TRUE
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Cost'
  AND eh.is_backfill = true
GROUP BY l.name
ORDER BY l.name;
```
