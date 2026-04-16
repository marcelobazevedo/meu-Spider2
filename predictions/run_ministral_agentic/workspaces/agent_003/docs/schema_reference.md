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
