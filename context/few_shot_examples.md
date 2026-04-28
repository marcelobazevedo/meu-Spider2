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

`Qual lote teve a maior média de consumo_medio na fazenda Aroeira em fevereiro de 2026?`

Reasoning hint:

- aggregate per lote
- return exactly one row (`LIMIT 1`)

SQL:

```sql
SELECT l.name AS lote,
       AVG(m.value) AS media_consumo_medio_fev
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Aroeira'
  AND k.name_kpi = 'consumo_medio'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY media_consumo_medio_fev DESC
LIMIT 1;
```

## Example 9

Question:

`Usando o valor mais recente por lote, mostre o total de vaca_mastite na fazenda Aroeira.`

Reasoning hint:

- first compute latest row per lote
- then sum in outer query

SQL:

```sql
SELECT SUM(latest.value) AS total_vacas_mastite_mais_recente
FROM (
  SELECT DISTINCT ON (l.id)
         l.id,
         m.value
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  JOIN public.lote l ON l.id = m.lote_id
  WHERE f.name = 'Aroeira'
    AND k.name_kpi = 'vaca_mastite'
  ORDER BY l.id, m.date_record DESC
) latest;
```

## Example 10

Question:

`Mostre as médias de gordura (fat) e proteína (pro) por lote na fazenda Aroeira em fevereiro de 2026.`

Reasoning hint:

- conditional aggregation by KPI
- one row per lote

SQL:

```sql
SELECT l.name AS lote,
       AVG(CASE WHEN k.name_kpi = 'fat' THEN m.value END) AS media_gordura_fev,
       AVG(CASE WHEN k.name_kpi = 'pro' THEN m.value END) AS media_proteina_fev
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Aroeira'
  AND k.name_kpi IN ('fat', 'pro')
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name;
```

## Example 11

Question:

`Pela view mensal, mostre a soma de Producao por lote em fevereiro de 2026.`

Reasoning hint:

- question explicitly asks monthly consolidated view

SQL:

```sql
SELECT lote_name AS lote,
       month_start AS mes,
       sum_value AS soma_producao_mes
FROM v_lote_kpi_monthly
WHERE name_kpi = 'Producao'
  AND month_start = DATE '2026-02-01'
ORDER BY lote_name;
```

## Example 12

Question:

`Pela view enriquecida, mostre a média de quality_score de Producao por lote na fazenda Aroeira entre janeiro e fevereiro de 2026.`

Reasoning hint:

- question explicitly asks enriched view
- quality metric should come from `quality_score`

SQL:

```sql
SELECT l.name AS lote,
       AVG(v.quality_score) AS media_quality_score_producao
FROM v_measure_enriched v
JOIN public.farm f ON f.id = v.farm_id
JOIN public.lote l ON l.id = v.lote_id
JOIN public.kpi k ON k.id = v.id_kpi_mea
WHERE f.name = 'Aroeira'
  AND k.name_kpi = 'Producao'
  AND v.date_record >= DATE '2026-01-01'
  AND v.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name;
```

## Example 13

Question:

`Liste os 3 maiores valores de Total Feed Cost da fazenda Aroeira em fevereiro de 2026.`

Reasoning hint:

- ranking top-N must keep context columns
- use deterministic ordering by value and date

SQL:

```sql
SELECT l.name AS lote,
       m.date_record AS data,
       m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Aroeira'
  AND k.name_kpi = 'Total Feed Cost'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
ORDER BY m.value DESC, m.date_record DESC
LIMIT 3;
```

## Example 14

Question:

`Quais são os três maiores valores de custo de alimentação na fazenda Aroeira em fevereiro de 2026, com lote, data e valor?`

Reasoning hint:

- "três maiores" is also top-3 intent
- output must keep contextual columns
- final query must constrain result cardinality to 3 rows

SQL:

```sql
SELECT l.name AS lote,
       m.date_record AS data,
       m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Aroeira'
  AND k.name_kpi = 'Total Feed Cost'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
ORDER BY m.value DESC, m.date_record DESC
FETCH FIRST 3 ROWS ONLY;
```
