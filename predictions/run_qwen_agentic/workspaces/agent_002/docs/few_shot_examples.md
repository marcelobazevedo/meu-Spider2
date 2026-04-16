# Few-Shot Examples

These examples are grounded in the real schema and should be used as prompt examples.

## Example 1

Question:

`Mostre a produção total da fazenda Parousia em janeiro de 2026.`

Reasoning hint:

- `producao` maps to `k.name_kpi = 'Producao'`
- measurements live in `public.measure`

SQL:

```sql
SELECT ROUND(SUM(m.value)::numeric, 4) AS total_producao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01';
```

## Example 2

Question:

`Qual é o DEL mais recente do Lote D da fazenda Parousia?`

Reasoning hint:

- `DEL` is a KPI name in `public.kpi`
- lot names live in `public.lote.name`

SQL:

```sql
SELECT l.name AS lote_name, m.date_record, m.value
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote D'
  AND k.name_kpi = 'DEL'
ORDER BY m.date_record DESC
LIMIT 1;
```

## Example 3

Question:

`Mostre os valores de gordura e proteína mais recentes da tabela complementar.`

Reasoning hint:

- this is not in `measure`
- use `public.dado_complementar`
- `gordura` and `proteina` are values of `atributo`

SQL:

```sql
WITH latest AS (
  SELECT MAX(data_ref) AS max_date
  FROM public.dado_complementar
)
SELECT d.atributo, d.value
FROM public.dado_complementar d
JOIN latest l ON d.data_ref = l.max_date
WHERE d.atributo IN ('gordura', 'proteina')
ORDER BY d.atributo;
```

## Example 4

Question:

`Quais lotes não possuem nenhuma medição registrada?`

Reasoning hint:

- use the real singular table name `lote`
- do not invent `lotes`

SQL:

```sql
SELECT l.id, l.name
FROM public.lote l
LEFT JOIN public.measure m ON m.lote_id = l.id
WHERE m.id IS NULL
ORDER BY l.id;
```
