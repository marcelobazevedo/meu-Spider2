# Schema Reference

Use only these PostgreSQL tables unless the task explicitly mentions `information_schema`.

## Hard constraints

- Do not invent intermediate tables.
- Do not pluralize table names unless the exact plural exists.
- Do not rename columns to Portuguese business labels inside the SQL source tables.
- Use the real schema names exactly as listed below.
- For SQL generation in this project, use base tables only (no views).

## Tables

### `public.farm`

- `id`: integer
- `name`: farm name
- `location`: farm location
- `ideagri`: external source identifier

Known value in this project:

- `Parousia`

### `public.lote`

- `id`: lot identifier
- `name`: lot name
- `type`: lot type

Known lots with measurements:

- `Lote A`
- `Lote B`
- `Lote C`
- `Lote D`
- `Lote E`
- `Lote N`

### `public.kpi`

- `id`: KPI identifier
- `name_kpi`: KPI business name
- `type_kpi`
- `type_measure`
- `id_objective_kpi`

### `public.measure`

- `id`: measurement row id
- `id_kpi_mea`: foreign key to `kpi.id`
- `lote_id`: foreign key to `lote.id`
- `farm_id`: foreign key to `farm.id`
- `date_record`: measurement date
- `value`: measured value

Main relationship pattern:

```sql
SELECT ...
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
```

### `public.dado_complementar`

- `id`
- `atributo`
- `data_ref`
- `value`

This table is separate from `measure`.

Use it for complementary indicators like:

- `preco`
- `gordura`
- `proteina`
- `ccs`
- `cbt`

Important:

- `dado_complementar.atributo` is textual business key.
- It should not be joined directly to `kpi.id` (integer) or `measure.id_kpi_mea`.
- For complementary questions, query `dado_complementar` directly unless question explicitly asks to correlate with KPI measurements.

### `public.lote_profile`

- `lote_id`: foreign key para `lote.id`
- `profile`: `jsonb` com contexto do lote
- `updated_at`

Campos comuns dentro de `profile`:

- `region`
- `capacity_band`
- `feeding_strategy`
- `risk_flags` (array json)
- `notes`

### `public.measure_event_history`

- `id`
- `measure_id`: foreign key para `measure.id`
- `event_type`
- `event_at`
- `payload` (`jsonb`)

Campos comuns dentro de `payload`:

- `source`
- `quality_score`
- `is_backfill`
- `tags` (array json)

Observação:

- `is_backfill` aqui está no JSON `payload` (não como coluna direta de `measure`).

## Operational notes (to avoid recurring errors)

- `public.measure` **não** possui `is_backfill` nem `flag_recomposicao_historico`.
- Se a pergunta citar backfill:
  - extraia de `public.measure_event_history.payload` com cast adequado.
- Se a pergunta citar nota de qualidade:
  - extraia `quality_score` de `public.measure_event_history.payload`.
- Para evitar duplicidade por múltiplos eventos da mesma medida:
  - use `LEFT JOIN LATERAL` para pegar o evento mais recente por `measure_id`.
- Para ordenação por data em queries com alias, prefira `m.date_record` (ou alias real do `SELECT` atual).

Padrão recomendado para enriquecer `measure` com metadados do último evento:

```sql
LEFT JOIN LATERAL (
  SELECT
    (meh.payload->>'quality_score')::numeric AS quality_score,
    COALESCE((meh.payload->>'is_backfill')::boolean, false) AS is_backfill
  FROM public.measure_event_history meh
  WHERE meh.measure_id = m.id
  ORDER BY meh.event_at DESC
  LIMIT 1
) eh ON TRUE
```

Anti-patterns that must be avoided:

- `AVG(m.value)` is not `nota de qualidade`.
- `is_backfill` is not a column of `measure`.
- `SELECT * FROM lote` is not a valid answer for backfill-count questions.

Padrão recomendado para “mais recente por indicador complementar”:

```sql
WITH ranked AS (
  SELECT
    d.atributo,
    d.data_ref,
    d.value,
    ROW_NUMBER() OVER (PARTITION BY d.atributo ORDER BY d.data_ref DESC) AS rn
  FROM public.dado_complementar d
)
SELECT atributo, data_ref, value
FROM ranked
WHERE rn = 1
ORDER BY atributo;
```

Padrão recomendado para “mais recente por lote com nota de qualidade”:

```sql
WITH latest_per_lote AS (
  SELECT DISTINCT ON (l.id)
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
  WHERE f.name = 'Parousia'
    AND k.name_kpi = 'consumo_medio'
  ORDER BY l.id, m.date_record DESC
)
SELECT lote, data, valor, nota_qualidade
FROM latest_per_lote
ORDER BY lote;
```

Padrão recomendado para “recomposição de histórico por lote” sem alias lateral:

```sql
WITH latest_events AS (
  SELECT
    meh.measure_id,
    COALESCE((meh.payload->>'is_backfill')::boolean, false) AS is_backfill,
    ROW_NUMBER() OVER (PARTITION BY meh.measure_id ORDER BY meh.event_at DESC) AS rn
  FROM public.measure_event_history meh
)
SELECT
  l.name AS lote,
  COUNT(*) AS quantidade
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
LEFT JOIN latest_events le
  ON le.measure_id = m.id
 AND le.rn = 1
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Cost'
  AND COALESCE(le.is_backfill, false) = true
GROUP BY l.name
ORDER BY l.name;
```

## Do not use these fake names

The model often hallucinates these. They do not exist:

- `lotes`
- `kpis`
- `indicadores`
- `registros`
- `producao`
- `consumo`
- `dados_complementares`
- `fazenda_parousia_lotes`
- `producao_lotes`
- `consumo_lotes`
