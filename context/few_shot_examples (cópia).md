# Few-Shot Examples

These examples are grounded in the real schema and should be used as prompt examples.

## Example 1

Question:

`Mostre a produção total da fazenda Aroeira em março de 2026.`

Reasoning hint:

- `producao` maps to `k.name_kpi = 'Producao'`
- measurements live in `public.measure`

SQL:

```sql
SELECT ROUND(SUM(m.value)::numeric, 4) AS producao_total_mar
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Aroeira'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-03-01'
  AND m.date_record < DATE '2026-04-01';
```

## Example 2

Question:

`Qual é o DEL mais recente do Lote C da fazenda Aroeira?`

Reasoning hint:

- `DEL` is a KPI name in `public.kpi`
- lot names live in `public.lote.name`

SQL:

```sql
SELECT m.value AS del_mais_recente_lote_c,
       m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Aroeira'
  AND l.name = 'Lote C'
  AND k.name_kpi = 'DEL'
ORDER BY m.date_record DESC
LIMIT 1;
```

## Example 3

Question:

`Mostre o Feed Efficiency mais recente de cada lote da fazenda Aroeira.`

Reasoning hint:

- recency per group, not global recency
- keep projection order as `lote`, `valor`, `data`

SQL:

```sql
SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS feed_efficiency_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Aroeira'
  AND k.name_kpi = 'Feed Efficiency'
ORDER BY l.id, m.date_record DESC;
```

## Example 4

Question:

`Mostre o valor mais recente dos atributos temperature, humidity e thi da tabela dado_complementar.`

Reasoning hint:

- latest value per attribute
- return 3 columns: attribute, value, date

SQL:

```sql
SELECT atributo,
       value AS valor_mais_recente,
       data_ref
FROM (
  SELECT DISTINCT ON (atributo)
    atributo,
    value,
    data_ref
  FROM public.dado_complementar
  WHERE atributo IN ('temperature', 'humidity', 'thi')
  ORDER BY atributo, data_ref DESC
) d
ORDER BY atributo;
```

## Example 5

Question:

`Qual a diferenca do Total Feed Cost entre Lote C e Lote D na fazenda Aroeira em janeiro de 2026 (C menos D)?`

Reasoning hint:

- do not return per-lote rows
- return final scalar metric only
- avoid nested aggregate calls in the same SELECT level (`MAX(SUM(...))` is invalid)
- when two aggregation levels are needed, split with CTE/subquery

SQL:

```sql
WITH prod AS (
  SELECT l.name AS lote,
         SUM(m.value) AS soma_feed_cost_jan
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  JOIN public.lote l ON l.id = m.lote_id
  WHERE f.name = 'Aroeira'
    AND k.name_kpi = 'Total Feed Cost'
    AND l.name IN ('Lote C', 'Lote D')
    AND m.date_record >= DATE '2026-01-01'
    AND m.date_record < DATE '2026-02-01'
  GROUP BY l.name
)
SELECT MAX(CASE WHEN lote = 'Lote C' THEN soma_feed_cost_jan END)
       - MAX(CASE WHEN lote = 'Lote D' THEN soma_feed_cost_jan END) AS diferenca_c_menos_d
FROM prod;
```

## Example 6

Question:

`Mostre a soma mensal de Feed Cost da fazenda Aroeira.`

Reasoning hint:

- month bucket must be date-like, not timestamp with timezone
- stable output order

SQL:

```sql
SELECT DATE_TRUNC('month', m.date_record)::date AS mes,
       SUM(m.value) AS soma_feed_cost_mes
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Aroeira'
  AND k.name_kpi = 'Feed Cost'
GROUP BY DATE_TRUNC('month', m.date_record)
ORDER BY mes;
```

## Example 7

Question:

`Liste os 3 maiores valores de Marmitas da fazenda Aroeira em janeiro de 2026.`

Reasoning hint:

- top-N output must include context columns (lote, data, valor)
- do not return only metric values for ranking questions

SQL:

```sql
SELECT l.name AS lote,
       m.date_record AS data_registro,
       m.value AS total_marmitas
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Aroeira'
  AND k.name_kpi = 'Marmitas'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
ORDER BY m.value DESC
LIMIT 3;
```

## Example 8

Question:

`Liste os 3 maiores valores de Feed Efficiency da fazenda Aroeira em fevereiro de 2026 com desempate por data mais recente.`

Reasoning hint:

- for ranking, keep deterministic ordering with explicit table-qualified columns
- do not use bare `data_record` in `ORDER BY`; prefer `m.date_record`

SQL:

```sql
SELECT l.name AS lote,
       m.date_record AS data_registro,
       m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Aroeira'
  AND k.name_kpi = 'Feed Efficiency'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
ORDER BY m.value DESC, m.date_record DESC
LIMIT 3;
```

## Example 9

Question:

`Na fazenda Aroeira, qual foi a média da nota de qualidade da produção por lote em fevereiro de 2026?`

Reasoning hint:

- quality score is not in `measure`; derive from `measure_event_history.payload`
- avoid duplicated rows by taking latest event per `measure_id`

SQL:

```sql
SELECT
  l.name AS lote,
  AVG(eh.quality_score) AS media_nota_qualidade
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
WHERE f.name = 'Aroeira'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
  AND eh.quality_score IS NOT NULL
GROUP BY l.name
ORDER BY l.name;
```

## Example 10

Question:

`Quantas medições marcadas como recomposição de histórico existem por lote para Feed Cost na fazenda Aroeira?`

Reasoning hint:

- backfill flag comes from `payload->>'is_backfill'`
- count rows after applying backfill filter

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
WHERE f.name = 'Aroeira'
  AND k.name_kpi = 'Feed Cost'
  AND eh.is_backfill = true
GROUP BY l.name
ORDER BY l.name;
```

## Example 11

Question:

`Mostre os 5 registros mais recentes de Consumo com menor nota de qualidade na fazenda Aroeira.`

Reasoning hint:

- ranking by quality ascending, tie-break by latest date
- keep context columns: lote, data, valor, nota_qualidade

SQL:

```sql
SELECT
  l.name AS lote,
  m.date_record AS data,
  m.value AS valor,
  eh.quality_score AS nota_qualidade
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
WHERE f.name = 'Aroeira'
  AND k.name_kpi = 'Consumo'
  AND eh.quality_score IS NOT NULL
ORDER BY eh.quality_score ASC, m.date_record DESC
LIMIT 5;
```

## Example 12

Question:

`Quais são os valores mais recentes de cada indicador complementar?`

Reasoning hint:

- complementary indicators are from `dado_complementar`
- latest must be per `atributo`

SQL:

```sql
SELECT
  x.atributo AS indicador,
  x.data_ref AS data,
  x.value AS valor
FROM (
  SELECT
    d.atributo,
    d.data_ref,
    d.value,
    ROW_NUMBER() OVER (PARTITION BY d.atributo ORDER BY d.data_ref DESC) AS rn
  FROM public.dado_complementar d
) x
WHERE x.rn = 1
ORDER BY x.atributo;
```

## Example 13

Question:

`Para cada indicador complementar, mostre a diferença entre o valor mais recente e o imediatamente anterior.`

Reasoning hint:

- use `LAG` by `atributo`
- keep one row per attribute for the latest date

SQL:

```sql
WITH historico AS (
  SELECT
    d.atributo,
    d.data_ref,
    d.value,
    LAG(d.value) OVER (PARTITION BY d.atributo ORDER BY d.data_ref) AS valor_anterior,
    ROW_NUMBER() OVER (PARTITION BY d.atributo ORDER BY d.data_ref DESC) AS rn
  FROM public.dado_complementar d
)
SELECT
  h.atributo AS indicador,
  h.data_ref AS data,
  h.value AS valor_atual,
  h.valor_anterior,
  (h.value - h.valor_anterior) AS diferenca
FROM historico h
WHERE h.rn = 1
ORDER BY h.atributo;
```

## Example 14

Question:

`No histórico complementar, quais foram os 3 maiores registros já observados, com indicador, data e valor?`

Reasoning hint:

- use only `dado_complementar`
- deterministic ordering with tie-break by date

SQL:

```sql
SELECT
  d.atributo AS indicador,
  d.data_ref AS data,
  d.value AS valor
FROM public.dado_complementar d
ORDER BY d.value DESC, d.data_ref DESC
LIMIT 3;
```

## Example 15

Question:

`Entre os lotes da fazenda Aroeira, qual possui o maior valor mais recente de preço do leite?`

Reasoning hint:

- compute latest per lote inside CTE
- outer query must use CTE aliases only (not `m.*`)

SQL:

```sql
WITH latest_per_lote AS (
  SELECT DISTINCT ON (l.id)
    l.name AS lote,
    m.date_record AS data_registro,
    m.value AS valor
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.lote l ON l.id = m.lote_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  WHERE f.name = 'Aroeira'
    AND k.name_kpi = 'preco_leite'
  ORDER BY l.id, m.date_record DESC
)
SELECT
  x.lote,
  x.data_registro,
  x.valor
FROM latest_per_lote x
ORDER BY x.valor DESC, x.data_registro DESC
LIMIT 1;
```

## Example 16

Question:

`Qual indicador complementar teve o maior valor na data mais recente disponível para ele?`

Reasoning hint:

- use only `dado_complementar`
- do not join `dado_complementar.atributo` to `kpi.id`

SQL:

```sql
WITH latest_per_attr AS (
  SELECT
    d.atributo,
    d.data_ref,
    d.value,
    ROW_NUMBER() OVER (PARTITION BY d.atributo ORDER BY d.data_ref DESC) AS rn
  FROM public.dado_complementar d
)
SELECT
  lpa.atributo AS indicador,
  lpa.data_ref AS data,
  lpa.value AS valor
FROM latest_per_attr lpa
WHERE lpa.rn = 1
ORDER BY lpa.value DESC, lpa.atributo
LIMIT 1;
```

## Example 17

Question:

`No Lote A da fazenda Aroeira, compare a média da nota de qualidade entre produção e DEL.`

Reasoning hint:

- quality metric is event metadata, not `m.value`
- compare by KPI names in output

SQL:

```sql
SELECT
  k.name_kpi AS indicador,
  AVG(eh.quality_score) AS media_qualidade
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
WHERE f.name = 'Aroeira'
  AND l.name = 'Lote A'
  AND k.name_kpi IN ('Producao', 'DEL')
  AND eh.quality_score IS NOT NULL
GROUP BY k.name_kpi
ORDER BY k.name_kpi;
```

## Example 18

Question:

`Quantas ocorrências de recomposição de histórico existem por lote para Feed Cost na fazenda Aroeira?`

Reasoning hint:

- count by lote
- use latest event metadata per measure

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
WHERE f.name = 'Aroeira'
  AND k.name_kpi = 'Feed Cost'
  AND eh.is_backfill = true
GROUP BY l.name
ORDER BY l.name;
```

## Example 19

Question:

`Qual é o registro mais recente de consumo médio por lote na fazenda Aroeira, trazendo dia, valor e nota de qualidade?`

Reasoning hint:

- latest per lote
- project quality from event history in same CTE scope
- final SELECT must not reference hidden aliases

SQL:

```sql
WITH latest_per_lote AS (
  SELECT DISTINCT ON (l.id)
    l.name AS lote,
    m.date_record AS dia,
    m.value AS valor,
    eh.quality_score AS nota_qualidade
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
  WHERE f.name = 'Aroeira'
    AND k.name_kpi = 'consumo_medio'
  ORDER BY l.id, m.date_record DESC
)
SELECT
  x.lote,
  x.dia,
  x.valor,
  x.nota_qualidade
FROM latest_per_lote x
ORDER BY x.lote;
```

## Example 20

Question:

`Quais indicadores complementares têm valor mais recente acima da média histórica do próprio indicador?`

Reasoning hint:

- both latest and historical average come from `dado_complementar`
- compare latest row to per-attribute average

SQL:

```sql
WITH ultimos AS (
  SELECT
    d.atributo,
    d.data_ref,
    d.value,
    ROW_NUMBER() OVER (PARTITION BY d.atributo ORDER BY d.data_ref DESC) AS rn
  FROM public.dado_complementar d
),
medias AS (
  SELECT
    d.atributo,
    AVG(d.value) AS media_historica
  FROM public.dado_complementar d
  GROUP BY d.atributo
)
SELECT
  u.atributo AS indicador,
  u.data_ref AS data,
  u.value AS valor_atual,
  m.media_historica
FROM ultimos u
JOIN medias m ON m.atributo = u.atributo
WHERE u.rn = 1
  AND u.value > m.media_historica
ORDER BY u.atributo;
```

## Example 21

Question:

`Quantas ocorrências marcadas como recomposição de histórico existem por lote para Feed Cost na fazenda Aroeira?`

Reasoning hint:

- avoid alias leak across scopes by using explicit CTE columns
- final output must be `lote, quantidade`

SQL:

```sql
WITH latest_events AS (
  SELECT
    meh.measure_id,
    COALESCE((meh.payload->>'is_backfill')::boolean, false) AS is_backfill,
    ROW_NUMBER() OVER (PARTITION BY meh.measure_id ORDER BY meh.event_at DESC) AS rn
  FROM public.measure_event_history meh
),
base AS (
  SELECT
    l.name AS lote,
    COALESCE(le.is_backfill, false) AS is_backfill
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.lote l ON l.id = m.lote_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  LEFT JOIN latest_events le
    ON le.measure_id = m.id
   AND le.rn = 1
  WHERE f.name = 'Aroeira'
    AND k.name_kpi = 'Feed Cost'
)
SELECT
  b.lote,
  COUNT(*) AS quantidade
FROM base b
WHERE b.is_backfill = true
GROUP BY b.lote
ORDER BY b.lote;
```
