# Zero-Shot Grounding (Schema + Contract)

CORE_TABLES = ["measure", "kpi", "lote", "farm", "dado_complementar"]

SCHEMA REAL (PostgreSQL):
- measure(id, id_kpi_mea, lote_id, farm_id, date_record, value)
- kpi(id, name_kpi, type_kpi, type_measure, id_objective_kpi)
- lote(id, name, type)
- farm(id, name, location, ideagri)
- dado_complementar(id, atributo, data_ref, value)
- v_lote_kpi_monthly(lote_name, name_kpi, month_start, avg_value, sum_value, min_value, max_value, obs_count, avg_quality_score)
- v_measure_enriched(measure_id, id_kpi_mea, lote_id, farm_id, date_record, value, region, capacity_band, quality_score, is_backfill)

REGRAS CRÍTICAS:
- Use SQL PostgreSQL.
- Use apenas tabelas/colunas reais acima.
- Para KPI, use JOIN measure->kpi por k.id = m.id_kpi_mea e filtre por k.name_kpi.
- Para perguntas por lote, use JOIN lote e GROUP BY/ORDER BY determinístico quando necessário.
- Para "mais recente de cada lote", use DISTINCT ON (l.id) com ORDER BY l.id, m.date_record DESC.
- Para mensal, use DATE_TRUNC('month', ... )::date (ou v_lote_kpi_monthly quando a pergunta pedir view mensal).
- Retorne apenas SQL puro entre ```sql ... ```.

REGRAS OPERACIONAIS (BENCHMARK ATUAL):
- Use nomes exatos de KPI em `k.name_kpi` (case-sensitive em texto): `Producao`, `consumo_medio`, `Feed Cost`, `Feed Efficiency`, `DEL`, `Marmitas`, `Total Feed Cost`, `vaca_mastite`, `fat`, `pro`, `preco_leite`.
- Para perguntas da fazenda Parousia, sempre filtre `f.name = 'Parousia'`.
- `farm_id` pertence a `measure` (não use `l.farm_id`).
- Para "mais recente do lote X", use `ORDER BY m.date_record DESC LIMIT 1`.
- Para "mais recente de cada lote", use `DISTINCT ON (l.id)` e preserve saída `lote, valor, data`.
- Para janela mensal de janeiro/fevereiro de 2026, use intervalo semiaberto com `>= DATE` e `< DATE`.
- Para perguntas escalares (total/diferença), retorne 1 linha e 1 coluna final.
- Para diferença "A menos B", agregue em CTE por lote e subtraia no SELECT final.
- Para top-3, use `ORDER BY m.value DESC LIMIT 3` e inclua contexto (`lote`, `data`, `valor`).
- Para `dado_complementar` por atributo mais recente, use `DISTINCT ON (atributo)` com `ORDER BY atributo, data_ref DESC`.
- Para "view mensal", use `v_lote_kpi_monthly`; para "view enriquecida"/`quality_score`, use `v_measure_enriched`.
- Evite SQL de outros dialetos: não use `TOP`, `strftime`, `NVL`, `QUALIFY`.
- Nunca responda com SQL genérico de fallback (`SELECT * ... LIMIT 5`).
- Para "média ... por lote", ordene pelo valor agregado em ordem decrescente, salvo pedido explícito diferente.
- Para "valor mais recente por lote" seguido de "total", retorne uma única coluna escalar com `SUM(...)` sobre subquery de recência por lote.
