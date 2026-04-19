# Schema Reference

Use only these PostgreSQL tables unless the task explicitly mentions `information_schema`.

## Hard constraints

- Do not invent intermediate tables.
- Do not pluralize table names unless the exact plural exists.
- Do not rename columns to Portuguese business labels inside the SQL source tables.
- Use the real schema names exactly as listed below.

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

## Views

### `public.v_measure_enriched`

View para consulta de medições com contexto de perfil e qualidade.

Principais colunas:

- `measure_id`, `id_kpi_mea`, `lote_id`, `farm_id`, `date_record`, `value`
- `region`, `capacity_band`
- `quality_score`, `is_backfill`

### `public.v_lote_kpi_monthly`

View mensal agregada por lote e KPI.

Principais colunas:

- `lote_name`
- `name_kpi`
- `month_start`
- `avg_value`, `sum_value`, `min_value`, `max_value`
- `obs_count`
- `avg_quality_score`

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
