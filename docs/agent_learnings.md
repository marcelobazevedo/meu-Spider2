- **[KPI ID]** Producao: 104 (Task: pg_001)
- **[Farm ID]** Parousia: 1 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Mostre a produção total da fazenda Parousia em 2026. || sql=SELECT SUM(m.value) AS producao_total_2026
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 3825.32, "sql_generator_ms": 2827.21, "executor_repair_ms": 112.89} (Task: pg_001)
- **[Farm ID]** Parousia: 1 (Task: pg_002)
- **[KPI ID]** Producao: 104 (Task: pg_002)
- **[solved_sql]** task_sql::pg_002: question=Mostre a produção total da fazenda Parousia em janeiro de 2026. || sql=SELECT SUM(m.value) AS total_producao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'; (Task: pg_002)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 3929.78, "sql_generator_ms": 2808.58, "executor_repair_ms": 125.71} (Task: pg_002)
- **[KPI ID]** Producao: 104 (Task: pg_003)
- **[Farm ID]** Parousia: 1 (Task: pg_003)
- **[solved_sql]** task_sql::pg_003: question=Mostre a media de producao por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote, AVG(m.value) AS media_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_003)
- **[stage_metrics]** task_metrics::pg_003: {"planner_ms": 4305.08, "sql_generator_ms": 4782.95, "executor_repair_ms": 122.37} (Task: pg_003)
- **[Farm ID]** Parousia: 1 (Task: pg_004)
- **[KPI ID]** Producao: 104 (Task: pg_004)
- **[solved_sql]** task_sql::pg_004: question=Mostre a producao mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS producao_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
ORDER BY l.id, m.date_record DESC; (Task: pg_004)
- **[stage_metrics]** task_metrics::pg_004: {"planner_ms": 3640.82, "sql_generator_ms": 4769.06, "executor_repair_ms": 96.75} (Task: pg_004)
- **[KPI ID]** Producao: 104 (Task: pg_005)
- **[Farm ID]** Parousia: 1 (Task: pg_005)
- **[solved_sql]** task_sql::pg_005: question=Mostre a produção total da fazenda Parousia em fevereiro de 2026. || sql=SELECT SUM(m.value) AS producao_total
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_005)
- **[stage_metrics]** task_metrics::pg_005: {"planner_ms": 3924.42, "sql_generator_ms": 2785.54, "executor_repair_llm_ms": 2682.31, "executor_repair_attempts": 2.0, "executor_repair_ms": 110.41} (Task: pg_005)
- **[Farm ID]** Parousia: 1 (Task: pg_006)
- **[KPI ID]** consumo_medio: 107 (Task: pg_006)
- **[solved_sql]** task_sql::pg_006: question=Qual lote teve a maior media de consumo_medio na fazenda Parousia em fevereiro de 2026? || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_consumo_medio
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi IN ('consumo_medio', 'Consumo')
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY media_consumo_medio DESC
LIMIT 1; (Task: pg_006)
- **[stage_metrics]** task_metrics::pg_006: {"planner_ms": 4217.31, "sql_generator_ms": 3183.88, "executor_repair_ms": 109.79} (Task: pg_006)
- **[KPI ID]** Feed Cost: 117 (Task: pg_007)
- **[Farm ID]** Parousia: 1 (Task: pg_007)
- **[solved_sql]** task_sql::pg_007: question=Mostre a media de Feed Cost por lote na fazenda Parousia em janeiro de 2026. || sql=SELECT l.name AS lote_name, AVG(m.value) AS media_feed_cost
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi IN ('Feed Cost', 'Feed Efficiency')
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_007)
- **[stage_metrics]** task_metrics::pg_007: {"planner_ms": 4196.12, "sql_generator_ms": 5027.46, "executor_repair_ms": 123.14} (Task: pg_007)
- **[Farm ID]** Parousia: 1 (Task: pg_008)
- **[Lote ID]** Lote D: 20 (Task: pg_008)
- **[solved_sql]** task_sql::pg_008: question=Mostre o DEL mais recente do lote D da fazenda Parousia. || sql=SELECT m.value AS del_mais_recente,
       m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote D'
  AND k.name_kpi = 'DEL'
ORDER BY m.date_record DESC
LIMIT 1; (Task: pg_008)
- **[stage_metrics]** task_metrics::pg_008: {"planner_ms": 3660.32, "sql_generator_ms": 2772.26, "executor_repair_ms": 114.11} (Task: pg_008)
- **[KPI ID]** Feed Efficiency: 117 (Task: pg_009)
- **[Farm ID]** Parousia: 1 (Task: pg_009)
- **[solved_sql]** task_sql::pg_009: question=Mostre a media de Feed Efficiency por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote, AVG(m.value) AS media_feed_efficiency
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Efficiency'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_009)
- **[stage_metrics]** task_metrics::pg_009: {"planner_ms": 4272.59, "sql_generator_ms": 4815.96, "executor_repair_ms": 118.17} (Task: pg_009)
- **[KPI ID]** Marmitas: 113 (Task: pg_010)
- **[Farm ID]** Parousia: 1 (Task: pg_010)
- **[Lote ID]** Lote C: 19 (Task: pg_010)
- **[solved_sql]** task_sql::pg_010: question=Mostre o total de Marmitas do lote C da fazenda Parousia em janeiro e fevereiro de 2026. || sql=SELECT SUM(m.value) AS total_marmitas
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote C'
  AND k.name_kpi IN ('Marmitas', 'Peso Marmitas', 'Total Feed Cost')
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_010)
- **[stage_metrics]** task_metrics::pg_010: {"planner_ms": 4515.66, "sql_generator_ms": 5924.7, "executor_repair_ms": 105.63} (Task: pg_010)
- **[KPI ID]** preco_leite: 106 (Task: pg_011)
- **[Farm ID]** Parousia: 1 (Task: pg_011)
- **[solved_sql]** task_sql::pg_011: question=Mostre o preco_leite mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS preco_leite_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'preco_leite'
ORDER BY l.id, m.date_record DESC; (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_011: {"planner_ms": 3434.27, "sql_generator_ms": 5728.92, "executor_repair_ms": 109.54} (Task: pg_011)
- **[KPI ID]** vaca_mastite: 107 (Task: pg_012)
- **[Farm ID]** Parousia: 1 (Task: pg_012)
- **[solved_sql]** task_sql::pg_012: question=Utilizando o valor mais recente por lote, mostre o total de vaca_mastite na fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS vaca_mastite,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'vaca_mastite'
ORDER BY l.id, m.date_record DESC; (Task: pg_012)
- **[stage_metrics]** task_metrics::pg_012: {"planner_ms": 3546.21, "sql_generator_ms": 4696.98, "executor_repair_ms": 124.9} (Task: pg_012)
- **[KPI ID]** fat: 104 (Task: pg_013)
- **[KPI ID]** pro: 105 (Task: pg_013)
- **[Farm ID]** Parousia: 1 (Task: pg_013)
- **[solved_sql]** task_sql::pg_013: question=Mostre as medias de gordura (fat) e proteina (pro) por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT m.value, k.name_kpi, l.name AS lote_name, f.name AS farm_name, m.date_record
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi IN ('fat', 'pro')
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
LIMIT 5; (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_013: {"planner_ms": 4193.39, "sql_generator_ms": 5460.7, "executor_repair_ms": 117.23} (Task: pg_013)
- **[KPI ID]** Total Feed Cost: 117 (Task: pg_014)
- **[Farm ID]** Parousia: 1 (Task: pg_014)
- **[solved_sql]** task_sql::pg_014: question=Liste os 3 maiores valores de Total Feed Cost da fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote,
       m.date_record AS data_registro,
       SUM(m.value) AS total_feed_cost
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi IN ('Feed Cost', 'Total Feed Cost', 'IoFC / litro', 'Feed Efficiency')
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name, m.date_record
ORDER BY total_feed_cost DESC
LIMIT 3; (Task: pg_014)
- **[stage_metrics]** task_metrics::pg_014: {"planner_ms": 4263.08, "sql_generator_ms": 3326.65, "executor_repair_ms": 119.93} (Task: pg_014)
- **[KPI ID]** Producao: 104 (Task: pg_015)
- **[Farm ID]** Parousia: 1 (Task: pg_015)
- **[Lote ID]** Lote A: 17 (Task: pg_015)
- **[Lote ID]** Lote B: 18 (Task: pg_015)
- **[solved_sql]** task_sql::pg_015: question=Qual a diferenca da producao total entre Lote A e Lote B na fazenda Parousia em fevereiro de 2026 (A menos B)? || sql=WITH prod AS (
  SELECT l.name AS lote,
         SUM(m.value) AS soma_producao_fev
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  JOIN public.lote l ON l.id = m.lote_id
  WHERE f.name = 'Parousia'
    AND k.name_kpi = 'Producao'
    AND l.name IN ('Lote A', 'Lote B')
    AND m.date_record >= DATE '2026-02-01'
    AND m.date_record < DATE '2026-03-01'
  GROUP BY l.name
)
SELECT MAX(CASE WHEN lote = 'Lote A' THEN soma_producao_fev END)
       - MAX(CASE WHEN lote = 'Lote B' THEN soma_producao_fev END) AS diferenca_a_menos_b
FROM prod; (Task: pg_015)
- **[stage_metrics]** task_metrics::pg_015: {"planner_ms": 4400.79, "sql_generator_ms": 3727.73, "executor_repair_ms": 125.64} (Task: pg_015)
- **[KPI ID]** Producao: 104 (Task: pg_016)
- **[Farm ID]** Parousia: 1 (Task: pg_016)
- **[solved_sql]** task_sql::pg_016: question=Quantas medicoes de Producao existem por lote na fazenda Parousia? || sql=SELECT l.name AS lote, COUNT(m.id) AS quantidade_medicoes
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
GROUP BY l.name
ORDER BY l.name; (Task: pg_016)
- **[stage_metrics]** task_metrics::pg_016: {"planner_ms": 3613.67, "sql_generator_ms": 2631.94, "executor_repair_ms": 111.96} (Task: pg_016)
- **[KPI ID]** gordura: 104 (Task: pg_017)
- **[KPI ID]** proteina: 105 (Task: pg_017)
- **[KPI ID]** preco: 106 (Task: pg_017)
- **[solved_sql]** task_sql::pg_017: question=Mostre o valor mais recente dos atributos gordura, proteina e preco da tabela dado_complementar. || sql=SELECT DISTINCT ON (k.name_kpi)
  k.name_kpi AS atributo,
  m.value AS valor_mais_recente,
  m.date_record AS data_ref
FROM public.measure m
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi IN ('fat', 'pro', 'preco_leite', 'Marmitas', 'IoFC / litro')
ORDER BY k.name_kpi, m.date_record DESC; (Task: pg_017)
- **[stage_metrics]** task_metrics::pg_017: {"planner_ms": 3481.4, "sql_generator_ms": 4265.5, "executor_repair_llm_ms": 2356.73, "executor_repair_attempts": 4.0, "executor_repair_ms": 116.52} (Task: pg_017)
- **[Farm ID]** Parousia: 1 (Task: pg_018)
- **[KPI ID]** Producao: 104 (Task: pg_018)
- **[solved_sql]** task_sql::pg_018: question=Mostre a soma mensal de Producao da fazenda Parousia. || sql=SELECT 
  DATE_TRUNC('month', m.date_record)::date AS data,
  SUM(m.value) AS soma_producao
FROM 
  public.measure m
JOIN 
  public.kpi k ON k.id = m.id_kpi_mea
JOIN 
  public.farm f ON f.id = m.farm_id
WHERE 
  k.name_kpi = 'Producao'
  AND f.name = 'Parousia'
GROUP BY 
  DATE_TRUNC('month', m.date_record)::date
ORDER BY 
  data; (Task: pg_018)
- **[stage_metrics]** task_metrics::pg_018: {"planner_ms": 3720.94, "sql_generator_ms": 2822.97, "executor_repair_ms": 124.51} (Task: pg_018)
- **[KPI ID]** Producao: 104 (Task: pg_019)
- **[solved_sql]** task_sql::pg_019: question=Pela view mensal, mostre a soma de Producao por lote em fevereiro de 2026. || sql=SELECT lote_name AS lote, month_start AS mes, sum_value AS soma_producao_mes FROM v_lote_kpi_monthly WHERE name_kpi = 'Producao' AND month_start = DATE '2026-02-01' ORDER BY lote_name; (Task: pg_019)
- **[stage_metrics]** task_metrics::pg_019: {"planner_ms": 3831.25, "sql_generator_ms": 4652.79, "executor_repair_ms": 115.66} (Task: pg_019)
- **[KPI ID]** Producao: 104 (Task: pg_020)
- **[Farm ID]** Parousia: 1 (Task: pg_020)
- **[solved_sql]** task_sql::pg_020: question=Pela view enriquecida, mostre a media de quality_score de Producao por lote na fazenda Parousia entre janeiro e fevereiro de 2026. || sql=SELECT l.name AS lote, AVG(v.quality_score) AS media_quality_score_producao FROM v_measure_enriched v JOIN farm f ON f.id = v.farm_id JOIN lote l ON l.id = v.lote_id JOIN kpi k ON k.id = v.id_kpi_mea WHERE 1=1 AND f.name = 'Parousia' AND k.name_kpi = 'Producao' AND v.date_record >= DATE '2026-01-01' AND v.date_record < DATE '2026-03-01' GROUP BY l.name ORDER BY l.name; (Task: pg_020)
- **[stage_metrics]** task_metrics::pg_020: {"planner_ms": 4514.34, "sql_generator_ms": 3064.6, "executor_repair_ms": 118.48} (Task: pg_020)
- **[KPI ID]** Producao: 104 (Task: pg_001)
- **[Farm ID]** Parousia: 1 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Mostre a produção total da fazenda Parousia em 2026. || sql=SELECT SUM(m.value) AS producao_total_2026
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 3914.41, "sql_generator_ms": 4416.93, "executor_repair_ms": 115.67} (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 4157.82, "sql_generator_ms": 4844.36, "executor_repair_llm_ms": 3342.07, "executor_repair_attempts": 2.0, "executor_repair_ms": 6621.96} (Task: pg_002)
- **[Farm ID]** Parousia: 1 (Task: pg_003)
- **[KPI ID]** Producao: 104 (Task: pg_003)
- **[solved_sql]** task_sql::pg_003: question=Mostre a media de producao por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote, AVG(m.value) AS media_producao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_003)
- **[stage_metrics]** task_metrics::pg_003: {"planner_ms": 4322.98, "sql_generator_ms": 5126.45, "executor_repair_ms": 113.81} (Task: pg_003)
- **[KPI ID]** Producao: 104 (Task: pg_004)
- **[Farm ID]** Parousia: 1 (Task: pg_004)
- **[solved_sql]** task_sql::pg_004: question=Mostre a producao mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS producao_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
ORDER BY l.id, m.date_record DESC; (Task: pg_004)
- **[stage_metrics]** task_metrics::pg_004: {"planner_ms": 3492.46, "sql_generator_ms": 4844.57, "executor_repair_ms": 107.66} (Task: pg_004)
- **[Farm ID]** Parousia: 1 (Task: pg_005)
- **[KPI ID]** Producao: 104 (Task: pg_005)
- **[solved_sql]** task_sql::pg_005: question=Mostre a produção total da fazenda Parousia em fevereiro de 2026. || sql=SELECT SUM(m.value) AS producao_total
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_005)
- **[stage_metrics]** task_metrics::pg_005: {"planner_ms": 3726.67, "sql_generator_ms": 2805.78, "executor_repair_ms": 116.19} (Task: pg_005)
- **[Farm ID]** Parousia: 1 (Task: pg_006)
- **[KPI ID]** consumo_medio: 108 (Task: pg_006)
- **[solved_sql]** task_sql::pg_006: question=Qual lote teve a maior media de consumo_medio na fazenda Parousia em fevereiro de 2026? || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_consumo_medio
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi IN ('consumo_medio', 'Consumo')
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY media_consumo_medio DESC
LIMIT 1; (Task: pg_006)
- **[stage_metrics]** task_metrics::pg_006: {"planner_ms": 4175.37, "sql_generator_ms": 3262.35, "executor_repair_ms": 110.12} (Task: pg_006)
- **[KPI ID]** Feed Cost: 117 (Task: pg_007)
- **[Farm ID]** Parousia: 1 (Task: pg_007)
- **[solved_sql]** task_sql::pg_007: question=Mostre a media de Feed Cost por lote na fazenda Parousia em janeiro de 2026. || sql=SELECT l.name AS lote, AVG(m.value) AS media_feed_cost
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi IN ('Feed Cost', 'Feed Efficiency')
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_007)
- **[stage_metrics]** task_metrics::pg_007: {"planner_ms": 4414.18, "sql_generator_ms": 4998.05, "executor_repair_ms": 105.58} (Task: pg_007)
- **[Lote ID]** Lote D: 19 (Task: pg_008)
- **[Farm ID]** Parousia: 1 (Task: pg_008)
- **[solved_sql]** task_sql::pg_008: question=Mostre o DEL mais recente do lote D da fazenda Parousia. || sql=SELECT m.value AS del_mais_recente,
       m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote D'
  AND k.name_kpi = 'DEL'
ORDER BY m.date_record DESC
LIMIT 1; (Task: pg_008)
- **[stage_metrics]** task_metrics::pg_008: {"planner_ms": 3732.24, "sql_generator_ms": 2799.14, "executor_repair_ms": 123.15} (Task: pg_008)
- **[KPI ID]** Feed Efficiency: 117 (Task: pg_009)
- **[Farm ID]** Parousia: 1 (Task: pg_009)
- **[solved_sql]** task_sql::pg_009: question=Mostre a media de Feed Efficiency por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote, AVG(m.value) AS media_feed_efficiency
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Efficiency'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_009)
- **[stage_metrics]** task_metrics::pg_009: {"planner_ms": 4230.77, "sql_generator_ms": 4985.67, "executor_repair_ms": 116.14} (Task: pg_009)
- **[Farm ID]** Parousia: 1 (Task: pg_010)
- **[Lote ID]** Lote C: 19 (Task: pg_010)
- **[solved_sql]** task_sql::pg_010: question=Mostre o total de Marmitas do lote C da fazenda Parousia em janeiro e fevereiro de 2026. || sql=SELECT SUM(m.value) AS total_marmitas
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi IN ('Marmitas', 'Peso Marmitas', 'Total Feed Cost')
  AND l.name = 'Lote C'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_010)
- **[stage_metrics]** task_metrics::pg_010: {"planner_ms": 4411.25, "sql_generator_ms": 7351.07, "executor_repair_llm_ms": 3091.07, "executor_repair_attempts": 2.0, "executor_repair_ms": 168.9} (Task: pg_010)
- **[KPI ID]** preco_leite: 106 (Task: pg_011)
- **[Farm ID]** Parousia: 1 (Task: pg_011)
- **[solved_sql]** task_sql::pg_011: question=Mostre o preco_leite mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS preco_leite_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'preco_leite'
ORDER BY l.id, m.date_record DESC; (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_011: {"planner_ms": 3499.89, "sql_generator_ms": 5731.58, "executor_repair_ms": 118.79} (Task: pg_011)
- **[KPI ID]** vaca_mastite: 107 (Task: pg_012)
- **[Farm ID]** Parousia: 1 (Task: pg_012)
- **[solved_sql]** task_sql::pg_012: question=Utilizando o valor mais recente por lote, mostre o total de vaca_mastite na fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS valor,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'vaca_mastite'
ORDER BY l.id, m.date_record DESC; (Task: pg_012)
- **[stage_metrics]** task_metrics::pg_012: {"planner_ms": 3590.47, "sql_generator_ms": 5228.66, "executor_repair_ms": 115.52} (Task: pg_012)
- **[KPI ID]** fat: 104 (Task: pg_013)
- **[KPI ID]** pro: 105 (Task: pg_013)
- **[Farm ID]** Parousia: 1 (Task: pg_013)
- **[solved_sql]** task_sql::pg_013: question=Mostre as medias de gordura (fat) e proteina (pro) por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT m.value, k.name_kpi, l.name AS lote, m.date_record
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi IN ('fat', 'pro')
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
LIMIT 5; (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_013: {"planner_ms": 4726.32, "sql_generator_ms": 5638.95, "executor_repair_ms": 113.67} (Task: pg_013)
- **[KPI ID]** Total Feed Cost: 117 (Task: pg_014)
- **[Farm ID]** Parousia: 1 (Task: pg_014)
- **[solved_sql]** task_sql::pg_014: question=Liste os 3 maiores valores de Total Feed Cost da fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote,
       m.date_record AS data_registro,
       m.value AS total_feed_cost
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi IN ('Feed Cost', 'Total Feed Cost', 'IoFC / litro', 'Feed Efficiency')
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
ORDER BY m.value DESC
LIMIT 3; (Task: pg_014)
- **[stage_metrics]** task_metrics::pg_014: {"planner_ms": 4369.96, "sql_generator_ms": 3239.4, "executor_repair_ms": 119.4} (Task: pg_014)
- **[KPI ID]** Producao: 104 (Task: pg_015)
- **[Farm ID]** Parousia: 1 (Task: pg_015)
- **[Lote ID]** Lote A: 17 (Task: pg_015)
- **[Lote ID]** Lote B: 18 (Task: pg_015)
- **[solved_sql]** task_sql::pg_015: question=Qual a diferenca da producao total entre Lote A e Lote B na fazenda Parousia em fevereiro de 2026 (A menos B)? || sql=SELECT l.name AS lote, SUM(m.value) AS soma_producao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND l.name IN ('Lote A', 'Lote B')
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_015)
- **[stage_metrics]** task_metrics::pg_015: {"planner_ms": 4416.66, "sql_generator_ms": 5828.09, "executor_repair_ms": 115.29} (Task: pg_015)
- **[KPI ID]** Producao: 104 (Task: pg_016)
- **[Farm ID]** Parousia: 1 (Task: pg_016)
- **[solved_sql]** task_sql::pg_016: question=Quantas medicoes de Producao existem por lote na fazenda Parousia? || sql=SELECT l.name AS lote,
       COUNT(*) AS quantidade_medicoes
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
GROUP BY l.name
ORDER BY l.name; (Task: pg_016)
- **[stage_metrics]** task_metrics::pg_016: {"planner_ms": 3719.84, "sql_generator_ms": 4410.99, "executor_repair_ms": 108.54} (Task: pg_016)
- **[KPI ID]** gordura: 104 (Task: pg_017)
- **[KPI ID]** proteina: 105 (Task: pg_017)
- **[KPI ID]** preco_leite: 106 (Task: pg_017)
- **[solved_sql]** task_sql::pg_017: question=Mostre o valor mais recente dos atributos gordura, proteina e preco da tabela dado_complementar. || sql=SELECT DISTINCT ON (dc.atributo)
  dc.atributo,
  dc.value AS valor_mais_recente,
  dc.data_ref
FROM dado_complementar dc
WHERE dc.atributo IN ('gordura', 'proteina', 'preco')
ORDER BY dc.atributo, dc.data_ref DESC; (Task: pg_017)
- **[stage_metrics]** task_metrics::pg_017: {"planner_ms": 3758.3, "sql_generator_ms": 3050.95, "executor_repair_ms": 110.71} (Task: pg_017)
- **[Farm ID]** Parousia: 1 (Task: pg_018)
- **[KPI ID]** Producao: 104 (Task: pg_018)
- **[solved_sql]** task_sql::pg_018: question=Mostre a soma mensal de Producao da fazenda Parousia. || sql=SELECT 
  DATE_TRUNC('month', m.date_record)::date AS mes,
  SUM(m.value) AS soma_producao
FROM 
  public.measure m
JOIN 
  public.farm f ON f.id = m.farm_id
JOIN 
  public.kpi k ON k.id = m.id_kpi_mea
WHERE 
  f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
GROUP BY 
  mes
ORDER BY 
  mes; (Task: pg_018)
- **[stage_metrics]** task_metrics::pg_018: {"planner_ms": 4001.74, "sql_generator_ms": 2781.7, "executor_repair_ms": 105.51} (Task: pg_018)
- **[KPI ID]** Producao: 104 (Task: pg_019)
- **[solved_sql]** task_sql::pg_019: question=Pela view mensal, mostre a soma de Producao por lote em fevereiro de 2026. || sql=SELECT lote_name AS lote, month_start AS mes, sum_value AS soma_producao_mes FROM v_lote_kpi_monthly WHERE name_kpi = 'Producao' AND month_start = DATE '2026-02-01' ORDER BY lote_name; (Task: pg_019)
- **[stage_metrics]** task_metrics::pg_019: {"planner_ms": 3826.82, "sql_generator_ms": 4740.99, "executor_repair_ms": 121.26} (Task: pg_019)
- **[KPI ID]** Producao: 104 (Task: pg_020)
- **[Farm ID]** Parousia: 1 (Task: pg_020)
- **[solved_sql]** task_sql::pg_020: question=Pela view enriquecida, mostre a media de quality_score de Producao por lote na fazenda Parousia entre janeiro e fevereiro de 2026. || sql=SELECT l.name AS lote, AVG(v.quality_score) AS media_quality_score_producao FROM v_measure_enriched v JOIN farm f ON f.id = v.farm_id JOIN lote l ON l.id = v.lote_id JOIN kpi k ON k.id = v.id_kpi_mea WHERE 1=1 AND f.name = 'Parousia' AND k.name_kpi = 'Producao' AND v.date_record >= DATE '2026-01-01' AND v.date_record < DATE '2026-03-01' GROUP BY l.name ORDER BY l.name; (Task: pg_020)
- **[stage_metrics]** task_metrics::pg_020: {"planner_ms": 4559.55, "sql_generator_ms": 4272.13, "executor_repair_ms": 111.81} (Task: pg_020)
- **[Farm ID]** Parousia: 1 (Task: pg_001)
- **[KPI ID]** Producao: 104 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Mostre a produção total da fazenda Parousia em 2026. || sql=SELECT SUM(m.value) AS producao_total_2026
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 3709.83, "sql_generator_ms": 4460.32, "executor_repair_ms": 109.46} (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 3974.0, "sql_generator_ms": 4424.78, "executor_repair_llm_ms": 2825.38, "executor_repair_attempts": 2.0, "executor_repair_ms": 6466.8} (Task: pg_002)
- **[KPI ID]** Producao: 104 (Task: pg_003)
- **[Farm ID]** Parousia: 1 (Task: pg_003)
- **[solved_sql]** task_sql::pg_003: question=Mostre a media de producao por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT * FROM measure LIMIT 5; (Task: pg_003)
- **[stage_metrics]** task_metrics::pg_003: {"planner_ms": 4285.52, "sql_generator_ms": 2589.24, "executor_repair_ms": 108.45} (Task: pg_003)
- **[Farm ID]** Parousia: 1 (Task: pg_004)
- **[KPI ID]** Producao: 104 (Task: pg_004)
- **[solved_sql]** task_sql::pg_004: question=Mostre a producao mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS producao_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
ORDER BY l.id, m.date_record DESC; (Task: pg_004)
- **[stage_metrics]** task_metrics::pg_004: {"planner_ms": 3640.53, "sql_generator_ms": 2812.59, "executor_repair_ms": 109.24} (Task: pg_004)
- **[KPI ID]** Producao: 104 (Task: pg_005)
- **[Farm ID]** Parousia: 1 (Task: pg_005)
- **[solved_sql]** task_sql::pg_005: question=Mostre a produção total da fazenda Parousia em fevereiro de 2026. || sql=SELECT SUM(m.value) AS producao_total
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_005)
- **[stage_metrics]** task_metrics::pg_005: {"planner_ms": 4096.96, "sql_generator_ms": 2791.66, "executor_repair_llm_ms": 2654.25, "executor_repair_attempts": 2.0, "executor_repair_ms": 118.81} (Task: pg_005)
- **[Farm ID]** Parousia: 1 (Task: pg_006)
- **[KPI ID]** consumo_medio: 108 (Task: pg_006)
- **[solved_sql]** task_sql::pg_006: question=Qual lote teve a maior media de consumo_medio na fazenda Parousia em fevereiro de 2026? || sql=WITH consumo_medio AS (
  SELECT l.name AS lote,
         AVG(m.value) AS media_consumo_medio
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  JOIN public.lote l ON l.id = m.lote_id
  WHERE f.name = 'Parousia'
    AND (k.name_kpi = 'consumo_medio' OR k.name_kpi = 'Consumo')
    AND m.date_record >= DATE '2026-02-01'
    AND m.date_record < DATE '2026-03-01'
  GROUP BY l.name
)
SELECT lote, media_consumo_medio
FROM consumo_medio
ORDER BY media_consumo_medio DESC
LIMIT 1; (Task: pg_006)
- **[stage_metrics]** task_metrics::pg_006: {"planner_ms": 4161.99, "sql_generator_ms": 3463.47, "executor_repair_ms": 125.35} (Task: pg_006)
- **[KPI ID]** Feed Cost: 118 (Task: pg_007)
- **[Farm ID]** Parousia: 1 (Task: pg_007)
- **[solved_sql]** task_sql::pg_007: question=Mostre a media de Feed Cost por lote na fazenda Parousia em janeiro de 2026. || sql=SELECT l.name AS lote, AVG(m.value) AS media_feed_cost
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi IN ('Feed Cost', 'Feed Efficiency')
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_007)
- **[stage_metrics]** task_metrics::pg_007: {"planner_ms": 4301.25, "sql_generator_ms": 5136.12, "executor_repair_ms": 112.83} (Task: pg_007)
- **[KPI ID]** DEL: 104 (Task: pg_008)
- **[Farm ID]** Parousia: 1 (Task: pg_008)
- **[Lote ID]** Lote D: 20 (Task: pg_008)
- **[solved_sql]** task_sql::pg_008: question=Mostre o DEL mais recente do lote D da fazenda Parousia. || sql=SELECT m.value AS del_mais_recente,
       m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote D'
  AND k.name_kpi = 'DEL'
ORDER BY m.date_record DESC
LIMIT 1; (Task: pg_008)
- **[stage_metrics]** task_metrics::pg_008: {"planner_ms": 3536.44, "sql_generator_ms": 2771.93, "executor_repair_ms": 116.56} (Task: pg_008)
- **[KPI ID]** Feed Efficiency: 118 (Task: pg_009)
- **[Farm ID]** Parousia: 1 (Task: pg_009)
- **[solved_sql]** task_sql::pg_009: question=Mostre a media de Feed Efficiency por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote, AVG(m.value) AS media_feed_efficiency
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Efficiency'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_009)
- **[stage_metrics]** task_metrics::pg_009: {"planner_ms": 4256.06, "sql_generator_ms": 4800.06, "executor_repair_ms": 123.73} (Task: pg_009)
- **[Farm ID]** Parousia: 1 (Task: pg_010)
- **[Lote ID]** Lote C: 19 (Task: pg_010)
- **[solved_sql]** task_sql::pg_010: question=Mostre o total de Marmitas do lote C da fazenda Parousia em janeiro e fevereiro de 2026. || sql=SELECT SUM(m.value) AS total_marmitas
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote C'
  AND k.name_kpi IN ('Marmitas', 'Peso Marmitas', 'Total Feed Cost')
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_010)
- **[stage_metrics]** task_metrics::pg_010: {"planner_ms": 4277.83, "sql_generator_ms": 5908.67, "executor_repair_ms": 115.54} (Task: pg_010)
- **[KPI ID]** preco_leite: 106 (Task: pg_011)
- **[Farm ID]** Parousia: 1 (Task: pg_011)
- **[solved_sql]** task_sql::pg_011: question=Mostre o preco_leite mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS preco_leite_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'preco_leite'
ORDER BY l.id, m.date_record DESC; (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_011: {"planner_ms": 3677.46, "sql_generator_ms": 5593.36, "executor_repair_ms": 119.83} (Task: pg_011)
- **[KPI ID]** vaca_mastite: 107 (Task: pg_012)
- **[Farm ID]** Parousia: 1 (Task: pg_012)
- **[solved_sql]** task_sql::pg_012: question=Utilizando o valor mais recente por lote, mostre o total de vaca_mastite na fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS vaca_mastite,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'vaca_mastite'
ORDER BY l.id, m.date_record DESC; (Task: pg_012)
- **[stage_metrics]** task_metrics::pg_012: {"planner_ms": 3528.93, "sql_generator_ms": 4594.39, "executor_repair_ms": 112.34} (Task: pg_012)
- **[KPI ID]** fat: 104 (Task: pg_013)
- **[KPI ID]** pro: 105 (Task: pg_013)
- **[Farm ID]** Parousia: 1 (Task: pg_013)
- **[solved_sql]** task_sql::pg_013: question=Mostre as medias de gordura (fat) e proteina (pro) por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT m.value, k.name_kpi, l.name AS lote, m.date_record
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi IN ('fat', 'pro')
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
LIMIT 5; (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_013: {"planner_ms": 4317.51, "sql_generator_ms": 5426.57, "executor_repair_ms": 104.11} (Task: pg_013)
- **[KPI ID]** Total Feed Cost: 117 (Task: pg_014)
- **[Farm ID]** Parousia: 1 (Task: pg_014)
- **[solved_sql]** task_sql::pg_014: question=Liste os 3 maiores valores de Total Feed Cost da fazenda Parousia em fevereiro de 2026. || sql=SELECT m.value, l.name AS lote_name, m.date_record
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi IN ('Feed Cost', 'Total Feed Cost', 'IoFC / litro', 'Feed Efficiency')
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
ORDER BY m.value DESC
LIMIT 3; (Task: pg_014)
- **[stage_metrics]** task_metrics::pg_014: {"planner_ms": 4610.74, "sql_generator_ms": 5387.33, "executor_repair_ms": 107.57} (Task: pg_014)
- **[KPI ID]** Producao: 104 (Task: pg_015)
- **[Farm ID]** Parousia: 1 (Task: pg_015)
- **[Lote ID]** Lote A: 17 (Task: pg_015)
- **[Lote ID]** Lote B: 18 (Task: pg_015)
- **[solved_sql]** task_sql::pg_015: question=Qual a diferenca da producao total entre Lote A e Lote B na fazenda Parousia em fevereiro de 2026 (A menos B)? || sql=WITH prod AS (
  SELECT l.name AS lote,
         SUM(m.value) AS soma_producao
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  JOIN public.lote l ON l.id = m.lote_id
  WHERE f.name = 'Parousia'
    AND k.name_kpi = 'Producao'
    AND l.name IN ('Lote A', 'Lote B')
    AND m.date_record >= DATE '2026-02-01'
    AND m.date_record < DATE '2026-03-01'
  GROUP BY l.name
)
SELECT MAX(CASE WHEN lote = 'Lote A' THEN soma_producao END)
       - MAX(CASE WHEN lote = 'Lote B' THEN soma_producao END) AS diferenca_a_menos_b
FROM prod; (Task: pg_015)
- **[stage_metrics]** task_metrics::pg_015: {"planner_ms": 4575.54, "sql_generator_ms": 7022.12, "executor_repair_ms": 113.3} (Task: pg_015)
- **[KPI ID]** Producao: 104 (Task: pg_016)
- **[Farm ID]** Parousia: 1 (Task: pg_016)
- **[solved_sql]** task_sql::pg_016: question=Quantas medicoes de Producao existem por lote na fazenda Parousia? || sql=SELECT l.name AS lote,
       COUNT(*) AS quantidade_medicoes
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
GROUP BY l.name
ORDER BY l.name; (Task: pg_016)
- **[stage_metrics]** task_metrics::pg_016: {"planner_ms": 3723.49, "sql_generator_ms": 4378.41, "executor_repair_ms": 114.44} (Task: pg_016)
- **[KPI ID]** gordura: 104 (Task: pg_017)
- **[KPI ID]** proteina: 105 (Task: pg_017)
- **[KPI ID]** preco: 106 (Task: pg_017)
- **[solved_sql]** task_sql::pg_017: question=Mostre o valor mais recente dos atributos gordura, proteina e preco da tabela dado_complementar. || sql=SELECT DISTINCT ON (atributo)
  atributo,
  value AS valor_mais_recente,
  data_ref
FROM public.dado_complementar
WHERE atributo IN ('fat', 'pro', 'preco_leite', 'Marmitas', 'IoFC / litro')
ORDER BY atributo, data_ref DESC; (Task: pg_017)
- **[stage_metrics]** task_metrics::pg_017: {"planner_ms": 3474.75, "sql_generator_ms": 4319.17, "executor_repair_llm_ms": 2209.29, "executor_repair_attempts": 4.0, "executor_repair_ms": 9044.86, "executor_empty_accepted": 1.0} (Task: pg_017)
- **[Farm ID]** Parousia: 1 (Task: pg_018)
- **[KPI ID]** Producao: 104 (Task: pg_018)
- **[solved_sql]** task_sql::pg_018: question=Mostre a soma mensal de Producao da fazenda Parousia. || sql=SELECT DATE_TRUNC('month', measure.date_record)::date AS mes, SUM(measure.value) AS soma_producao
FROM public.measure
JOIN public.farm ON farm.id = measure.farm_id
JOIN public.kpi ON kpi.id = measure.id_kpi_mea
WHERE farm.name = 'Parousia'
  AND kpi.name_kpi IN ('Producao', 'pro')
GROUP BY mes
ORDER BY mes; (Task: pg_018)
- **[stage_metrics]** task_metrics::pg_018: {"planner_ms": 4086.03, "sql_generator_ms": 3031.1, "executor_repair_ms": 103.25} (Task: pg_018)
- **[KPI ID]** Producao: 104 (Task: pg_019)
- **[solved_sql]** task_sql::pg_019: question=Pela view mensal, mostre a soma de Producao por lote em fevereiro de 2026. || sql=SELECT lote_name AS lote, month_start AS mes, sum_value AS soma_producao_mes FROM v_lote_kpi_monthly WHERE name_kpi = 'Producao' AND month_start = DATE '2026-02-01' ORDER BY lote_name; (Task: pg_019)
- **[stage_metrics]** task_metrics::pg_019: {"planner_ms": 3776.77, "sql_generator_ms": 2854.6, "executor_repair_ms": 115.77} (Task: pg_019)
- **[KPI ID]** Producao: 104 (Task: pg_020)
- **[Farm ID]** Parousia: 1 (Task: pg_020)
- **[solved_sql]** task_sql::pg_020: question=Pela view enriquecida, mostre a media de quality_score de Producao por lote na fazenda Parousia entre janeiro e fevereiro de 2026. || sql=SELECT l.name AS lote, AVG(v.quality_score) AS media_quality_score_producao FROM v_measure_enriched v JOIN farm f ON f.id = v.farm_id JOIN lote l ON l.id = v.lote_id JOIN kpi k ON k.id = v.id_kpi_mea WHERE 1=1 AND f.name = 'Parousia' AND k.name_kpi = 'Producao' AND v.date_record >= DATE '2026-01-01' AND v.date_record < DATE '2026-03-01' GROUP BY l.name ORDER BY l.name; (Task: pg_020)
- **[stage_metrics]** task_metrics::pg_020: {"planner_ms": 4314.23, "sql_generator_ms": 4220.68, "executor_repair_llm_ms": 2817.37, "executor_repair_attempts": 2.0, "executor_repair_ms": 117.21} (Task: pg_020)
- **[Farm ID]** Parousia: 1 (Task: pg_001)
- **[KPI ID]** Producao: 104 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Mostre a produção total da fazenda Parousia em 2026. || sql=SELECT SUM(m.value) AS producao_total_2026
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 3689.27, "sql_generator_ms": 2777.54, "executor_repair_ms": 112.17} (Task: pg_001)
- **[KPI ID]** Producao: 104 (Task: pg_002)
- **[Farm ID]** Parousia: 1 (Task: pg_002)
- **[solved_sql]** task_sql::pg_002: question=Mostre a produção total da fazenda Parousia em janeiro de 2026. || sql=SELECT SUM(m.value) AS total_producao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'; (Task: pg_002)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 3569.71, "sql_generator_ms": 2705.17, "executor_repair_ms": 105.04} (Task: pg_002)
- **[Farm ID]** Parousia: 1 (Task: pg_003)
- **[KPI ID]** Producao: 104 (Task: pg_003)
- **[solved_sql]** task_sql::pg_003: question=Mostre a media de producao por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote, AVG(m.value) AS media_producao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_003)
- **[stage_metrics]** task_metrics::pg_003: {"planner_ms": 4176.87, "sql_generator_ms": 4756.66, "executor_repair_ms": 104.89} (Task: pg_003)
- **[KPI ID]** Producao: 104 (Task: pg_004)
- **[Farm ID]** Parousia: 1 (Task: pg_004)
- **[solved_sql]** task_sql::pg_004: question=Mostre a producao mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS producao_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
ORDER BY l.id, m.date_record DESC; (Task: pg_004)
- **[stage_metrics]** task_metrics::pg_004: {"planner_ms": 3533.36, "sql_generator_ms": 4657.68, "executor_repair_ms": 110.97} (Task: pg_004)
- **[Farm ID]** Parousia: 1 (Task: pg_005)
- **[KPI ID]** Producao: 104 (Task: pg_005)
- **[solved_sql]** task_sql::pg_005: question=Mostre a produção total da fazenda Parousia em fevereiro de 2026. || sql=SELECT SUM(m.value) AS producao_total
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_005)
- **[stage_metrics]** task_metrics::pg_005: {"planner_ms": 3634.03, "sql_generator_ms": 2709.95, "executor_repair_ms": 108.49} (Task: pg_005)
- **[Farm ID]** Parousia: 1 (Task: pg_006)
- **[KPI ID]** consumo_medio: 108 (Task: pg_006)
- **[solved_sql]** task_sql::pg_006: question=Qual lote teve a maior media de consumo_medio na fazenda Parousia em fevereiro de 2026? || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_consumo_medio
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi IN ('consumo_medio', 'Consumo')
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY media_consumo_medio DESC
LIMIT 1; (Task: pg_006)
- **[stage_metrics]** task_metrics::pg_006: {"planner_ms": 4101.45, "sql_generator_ms": 3095.93, "executor_repair_ms": 111.6} (Task: pg_006)
- **[KPI ID]** Feed Cost: 117 (Task: pg_007)
- **[Farm ID]** Parousia: 1 (Task: pg_007)
- **[solved_sql]** task_sql::pg_007: question=Mostre a media de Feed Cost por lote na fazenda Parousia em janeiro de 2026. || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_feed_cost
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi IN ('Feed Cost', 'Feed Efficiency')
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_007)
- **[stage_metrics]** task_metrics::pg_007: {"planner_ms": 4095.07, "sql_generator_ms": 3030.37, "executor_repair_ms": 117.55} (Task: pg_007)
- **[KPI ID]** DEL: 104 (Task: pg_008)
- **[Farm ID]** Parousia: 1 (Task: pg_008)
- **[Lote ID]** Lote D: 20 (Task: pg_008)
- **[solved_sql]** task_sql::pg_008: question=Mostre o DEL mais recente do lote D da fazenda Parousia. || sql=SELECT m.value AS del_mais_recente,
       m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote D'
  AND k.name_kpi = 'DEL'
ORDER BY m.date_record DESC
LIMIT 1; (Task: pg_008)
- **[stage_metrics]** task_metrics::pg_008: {"planner_ms": 3582.48, "sql_generator_ms": 2611.02, "executor_repair_ms": 115.76} (Task: pg_008)
- **[KPI ID]** Feed Efficiency: 117 (Task: pg_009)
- **[Farm ID]** Parousia: 1 (Task: pg_009)
- **[solved_sql]** task_sql::pg_009: question=Mostre a media de Feed Efficiency por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote, AVG(m.value) AS media_feed_efficiency
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Efficiency'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_009)
- **[stage_metrics]** task_metrics::pg_009: {"planner_ms": 4201.74, "sql_generator_ms": 4895.35, "executor_repair_ms": 115.01} (Task: pg_009)
- **[KPI ID]** Marmitas: 113 (Task: pg_010)
- **[Farm ID]** Parousia: 1 (Task: pg_010)
- **[Lote ID]** Lote C: 19 (Task: pg_010)
- **[solved_sql]** task_sql::pg_010: question=Mostre o total de Marmitas do lote C da fazenda Parousia em janeiro e fevereiro de 2026. || sql=SELECT SUM(m.value) AS total_marmitas
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote C'
  AND k.name_kpi IN ('Marmitas', 'Peso Marmitas', 'Total Feed Cost')
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_010)
- **[stage_metrics]** task_metrics::pg_010: {"planner_ms": 4328.65, "sql_generator_ms": 5062.01, "executor_repair_ms": 144.68} (Task: pg_010)
- **[KPI ID]** preco_leite: 106 (Task: pg_011)
- **[Farm ID]** Parousia: 1 (Task: pg_011)
- **[solved_sql]** task_sql::pg_011: question=Mostre o preco_leite mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS preco_leite_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'preco_leite'
ORDER BY l.id, m.date_record DESC; (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_011: {"planner_ms": 3405.31, "sql_generator_ms": 5509.77, "executor_repair_ms": 109.67} (Task: pg_011)
- **[KPI ID]** vaca_mastite: 107 (Task: pg_012)
- **[Farm ID]** Parousia: 1 (Task: pg_012)
- **[solved_sql]** task_sql::pg_012: question=Utilizando o valor mais recente por lote, mostre o total de vaca_mastite na fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS vaca_mastite,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'vaca_mastite'
ORDER BY l.id, m.date_record DESC; (Task: pg_012)
- **[stage_metrics]** task_metrics::pg_012: {"planner_ms": 3440.35, "sql_generator_ms": 4559.15, "executor_repair_ms": 116.9} (Task: pg_012)
- **[KPI ID]** fat: 104 (Task: pg_013)
- **[KPI ID]** pro: 105 (Task: pg_013)
- **[Farm ID]** Parousia: 1 (Task: pg_013)
- **[solved_sql]** task_sql::pg_013: question=Mostre as medias de gordura (fat) e proteina (pro) por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT m.value, k.name_kpi, l.name AS lote_name, f.name AS farm_name, m.date_record
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi IN ('fat', 'pro')
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
LIMIT 5; (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_013: {"planner_ms": 4123.61, "sql_generator_ms": 5326.51, "executor_repair_ms": 114.19} (Task: pg_013)
- **[KPI ID]** Total Feed Cost: 117 (Task: pg_014)
- **[Farm ID]** Parousia: 1 (Task: pg_014)
- **[solved_sql]** task_sql::pg_014: question=Liste os 3 maiores valores de Total Feed Cost da fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote,
       m.date_record AS data_registro,
       SUM(m.value) AS total_feed_cost
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi IN ('Feed Cost', 'Total Feed Cost', 'IoFC / litro', 'Feed Efficiency')
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name, m.date_record
ORDER BY total_feed_cost DESC
LIMIT 3; (Task: pg_014)
- **[stage_metrics]** task_metrics::pg_014: {"planner_ms": 4214.15, "sql_generator_ms": 3152.49, "executor_repair_ms": 112.54} (Task: pg_014)
- **[KPI ID]** Producao: 104 (Task: pg_015)
- **[Farm ID]** Parousia: 1 (Task: pg_015)
- **[Lote ID]** Lote A: 17 (Task: pg_015)
- **[Lote ID]** Lote B: 18 (Task: pg_015)
- **[solved_sql]** task_sql::pg_015: question=Qual a diferenca da producao total entre Lote A e Lote B na fazenda Parousia em fevereiro de 2026 (A menos B)? || sql=WITH prod AS (
  SELECT l.name AS lote,
         SUM(m.value) AS soma_producao
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  JOIN public.lote l ON l.id = m.lote_id
  WHERE f.name = 'Parousia'
    AND k.name_kpi = 'Producao'
    AND l.name IN ('Lote A', 'Lote B')
    AND m.date_record >= DATE '2026-02-01'
    AND m.date_record < DATE '2026-03-01'
  GROUP BY l.name
)
SELECT MAX(CASE WHEN lote = 'Lote A' THEN soma_producao END)
       - MAX(CASE WHEN lote = 'Lote B' THEN soma_producao END) AS diferenca_a_menos_b
FROM prod; (Task: pg_015)
- **[stage_metrics]** task_metrics::pg_015: {"planner_ms": 4247.67, "sql_generator_ms": 3609.72, "executor_repair_ms": 115.55} (Task: pg_015)
- **[KPI ID]** Producao: 104 (Task: pg_016)
- **[Farm ID]** Parousia: 1 (Task: pg_016)
- **[solved_sql]** task_sql::pg_016: question=Quantas medicoes de Producao existem por lote na fazenda Parousia? || sql=SELECT l.name AS lote, COUNT(m.id) AS quantidade_medicoes
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi IN ('Producao', 'pro')
GROUP BY l.name
ORDER BY l.name; (Task: pg_016)
- **[stage_metrics]** task_metrics::pg_016: {"planner_ms": 3537.45, "sql_generator_ms": 4256.03, "executor_repair_ms": 105.76} (Task: pg_016)
- **[KPI ID]** gordura: 104 (Task: pg_017)
- **[KPI ID]** proteina: 105 (Task: pg_017)
- **[KPI ID]** preco: 106 (Task: pg_017)
- **[solved_sql]** task_sql::pg_017: question=Mostre o valor mais recente dos atributos gordura, proteina e preco da tabela dado_complementar. || sql=SELECT DISTINCT ON (atributo)
  atributo,
  value AS valor_mais_recente,
  data_ref
FROM public.dado_complementar
WHERE atributo IN ('fat', 'pro', 'preco_leite')
ORDER BY atributo, data_ref DESC; (Task: pg_017)
- **[stage_metrics]** task_metrics::pg_017: {"planner_ms": 3439.48, "sql_generator_ms": 5529.18, "executor_repair_llm_ms": 2158.8, "executor_repair_attempts": 4.0, "executor_repair_ms": 8892.28, "executor_empty_accepted": 1.0} (Task: pg_017)
- **[Farm ID]** Parousia: 1 (Task: pg_018)
- **[KPI ID]** Producao: 104 (Task: pg_018)
- **[solved_sql]** task_sql::pg_018: question=Mostre a soma mensal de Producao da fazenda Parousia. || sql=SELECT 
  DATE_TRUNC('month', measure.date_record)::date AS mes,
  SUM(measure.value) AS soma_producao
FROM 
  public.measure
JOIN 
  public.farm ON farm.id = measure.farm_id
JOIN 
  public.kpi ON kpi.id = measure.id_kpi_mea
WHERE 
  farm.name = 'Parousia'
  AND kpi.name_kpi IN ('Producao', 'pro')
GROUP BY 
  mes
ORDER BY 
  mes; (Task: pg_018)
- **[stage_metrics]** task_metrics::pg_018: {"planner_ms": 4004.4, "sql_generator_ms": 2764.57, "executor_repair_ms": 111.31} (Task: pg_018)
- **[KPI ID]** Producao: 104 (Task: pg_019)
- **[Lote ID]** Lote A: 17 (Task: pg_019)
- **[Lote ID]** Lote B: 18 (Task: pg_019)
- **[solved_sql]** task_sql::pg_019: question=Pela view mensal, mostre a soma de Producao por lote em fevereiro de 2026. || sql=SELECT lote_name AS lote, month_start AS mes, sum_value AS soma_producao_mes FROM v_lote_kpi_monthly WHERE name_kpi = 'Producao' AND month_start = DATE '2026-02-01' ORDER BY lote_name; (Task: pg_019)
- **[stage_metrics]** task_metrics::pg_019: {"planner_ms": 3742.05, "sql_generator_ms": 4220.77, "executor_repair_ms": 106.84} (Task: pg_019)
- **[KPI ID]** Producao: 104 (Task: pg_020)
- **[Farm ID]** Parousia: 1 (Task: pg_020)
- **[solved_sql]** task_sql::pg_020: question=Pela view enriquecida, mostre a media de quality_score de Producao por lote na fazenda Parousia entre janeiro e fevereiro de 2026. || sql=SELECT l.name AS lote, AVG(v.quality_score) AS media_quality_score_producao FROM v_measure_enriched v JOIN farm f ON f.id = v.farm_id JOIN lote l ON l.id = v.lote_id JOIN kpi k ON k.id = v.id_kpi_mea WHERE 1=1 AND f.name = 'Parousia' AND k.name_kpi = 'Producao' AND v.date_record >= DATE '2026-01-01' AND v.date_record < DATE '2026-03-01' GROUP BY l.name ORDER BY l.name; (Task: pg_020)
- **[stage_metrics]** task_metrics::pg_020: {"planner_ms": 4165.79, "sql_generator_ms": 4281.35, "executor_repair_ms": 117.86} (Task: pg_020)
- **[Farm ID]** Parousia: 1 (Task: pg_001)
- **[KPI ID]** Producao: 104 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Mostre a produção total da fazenda Parousia em 2026. || sql=SELECT SUM(m.value) AS producao_total_2026
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 3763.11, "sql_generator_ms": 2828.32, "executor_repair_ms": 114.99} (Task: pg_001)
- **[KPI ID]** Producao: 104 (Task: pg_002)
- **[Farm ID]** Parousia: 1 (Task: pg_002)
- **[solved_sql]** task_sql::pg_002: question=Mostre a produção total da fazenda Parousia em janeiro de 2026. || sql=SELECT SUM(m.value) AS total_producao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'; (Task: pg_002)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 3888.75, "sql_generator_ms": 2722.28, "executor_repair_ms": 112.3} (Task: pg_002)
- **[Farm ID]** Parousia: 1 (Task: pg_003)
- **[KPI ID]** Producao: 104 (Task: pg_003)
- **[solved_sql]** task_sql::pg_003: question=Mostre a media de producao por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote, AVG(m.value) AS media_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_003)
- **[stage_metrics]** task_metrics::pg_003: {"planner_ms": 4249.77, "sql_generator_ms": 4907.91, "executor_repair_ms": 121.33} (Task: pg_003)
- **[KPI ID]** Producao: 104 (Task: pg_004)
- **[Farm ID]** Parousia: 1 (Task: pg_004)
- **[solved_sql]** task_sql::pg_004: question=Mostre a producao mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS producao_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
ORDER BY l.id, m.date_record DESC; (Task: pg_004)
- **[stage_metrics]** task_metrics::pg_004: {"planner_ms": 3467.83, "sql_generator_ms": 5792.78, "executor_repair_ms": 112.31} (Task: pg_004)
- **[Farm ID]** Parousia: 1 (Task: pg_005)
- **[KPI ID]** Producao: 104 (Task: pg_005)
- **[solved_sql]** task_sql::pg_005: question=Mostre a produção total da fazenda Parousia em fevereiro de 2026. || sql=SELECT SUM(m.value) AS producao_total_fev
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_005)
- **[stage_metrics]** task_metrics::pg_005: {"planner_ms": 3652.53, "sql_generator_ms": 2771.08, "executor_repair_ms": 120.81} (Task: pg_005)
- **[Farm ID]** Parousia: 1 (Task: pg_006)
- **[KPI ID]** consumo_medio: 107 (Task: pg_006)
- **[solved_sql]** task_sql::pg_006: question=Qual lote teve a maior media de consumo_medio na fazenda Parousia em fevereiro de 2026? || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_consumo_medio
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'consumo_medio'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY media_consumo_medio DESC
LIMIT 1; (Task: pg_006)
- **[stage_metrics]** task_metrics::pg_006: {"planner_ms": 4052.71, "sql_generator_ms": 3098.54, "executor_repair_ms": 109.71} (Task: pg_006)
- **[KPI ID]** Feed Cost: 117 (Task: pg_007)
- **[Farm ID]** Parousia: 1 (Task: pg_007)
- **[solved_sql]** task_sql::pg_007: question=Mostre a media de Feed Cost por lote na fazenda Parousia em janeiro de 2026. || sql=SELECT l.name AS lote, AVG(m.value) AS media_feed_cost
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Cost'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_007)
- **[stage_metrics]** task_metrics::pg_007: {"planner_ms": 4218.27, "sql_generator_ms": 4788.48, "executor_repair_ms": 109.33} (Task: pg_007)
- **[KPI ID]** DEL: 104 (Task: pg_008)
- **[Farm ID]** Parousia: 1 (Task: pg_008)
- **[Lote ID]** Lote D: 20 (Task: pg_008)
- **[solved_sql]** task_sql::pg_008: question=Mostre o DEL mais recente do lote D da fazenda Parousia. || sql=SELECT m.value AS del_mais_recente,
       m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote D'
  AND k.name_kpi = 'DEL'
ORDER BY m.date_record DESC
LIMIT 1; (Task: pg_008)
- **[stage_metrics]** task_metrics::pg_008: {"planner_ms": 3571.47, "sql_generator_ms": 2787.16, "executor_repair_ms": 108.22} (Task: pg_008)
- **[KPI ID]** Feed Efficiency: 117 (Task: pg_009)
- **[Farm ID]** Parousia: 1 (Task: pg_009)
- **[solved_sql]** task_sql::pg_009: question=Mostre a media de Feed Efficiency por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote, AVG(m.value) AS media_feed_efficiency
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Efficiency'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY media_feed_efficiency; (Task: pg_009)
- **[stage_metrics]** task_metrics::pg_009: {"planner_ms": 4121.63, "sql_generator_ms": 4986.64, "executor_repair_ms": 113.2} (Task: pg_009)
- **[Farm ID]** Parousia: 1 (Task: pg_010)
- **[Lote ID]** Lote C: 19 (Task: pg_010)
- **[solved_sql]** task_sql::pg_010: question=Mostre o total de Marmitas do lote C da fazenda Parousia em janeiro e fevereiro de 2026. || sql=SELECT SUM(m.value) AS total_marmitas
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Marmitas'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-03-01'
  AND l.name = 'Lote C'; (Task: pg_010)
- **[stage_metrics]** task_metrics::pg_010: {"planner_ms": 4050.38, "sql_generator_ms": 4757.58, "executor_repair_llm_ms": 2827.99, "executor_repair_attempts": 2.0, "executor_repair_ms": 165.69} (Task: pg_010)
- **[KPI ID]** preco_leite: 106 (Task: pg_011)
- **[Farm ID]** Parousia: 1 (Task: pg_011)
- **[solved_sql]** task_sql::pg_011: question=Mostre o preco_leite mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS preco_leite_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'preco_leite'
ORDER BY l.id, m.date_record DESC; (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_011: {"planner_ms": 3446.94, "sql_generator_ms": 5729.26, "executor_repair_ms": 115.11} (Task: pg_011)
- **[KPI ID]** vaca_mastite: 107 (Task: pg_012)
- **[Farm ID]** Parousia: 1 (Task: pg_012)
- **[solved_sql]** task_sql::pg_012: question=Utilizando o valor mais recente por lote, mostre o total de vaca_mastite na fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS vaca_mastite,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'vaca_mastite'
ORDER BY l.id, m.date_record DESC; (Task: pg_012)
- **[stage_metrics]** task_metrics::pg_012: {"planner_ms": 3588.54, "sql_generator_ms": 4662.18, "executor_repair_ms": 112.54} (Task: pg_012)
- **[KPI ID]** fat: 104 (Task: pg_013)
- **[KPI ID]** pro: 105 (Task: pg_013)
- **[Farm ID]** Parousia: 1 (Task: pg_013)
- **[solved_sql]** task_sql::pg_013: question=Mostre as medias de gordura (fat) e proteina (pro) por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote, k.name_kpi, AVG(m.value) AS media_gordura_proteina
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi IN ('fat', 'pro')
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name, k.name_kpi
ORDER BY l.name, k.name_kpi; (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_013: {"planner_ms": 4184.72, "sql_generator_ms": 5274.44, "executor_repair_ms": 109.68} (Task: pg_013)
- **[KPI ID]** Total Feed Cost: 106 (Task: pg_014)
- **[Farm ID]** Parousia: 1 (Task: pg_014)
- **[solved_sql]** task_sql::pg_014: question=Liste os 3 maiores valores de Total Feed Cost da fazenda Parousia em fevereiro de 2026. || sql=SELECT m.value, l.name AS lote, m.date_record
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi IN ('Feed Cost', 'Total Feed Cost')
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
ORDER BY m.value DESC
LIMIT 3; (Task: pg_014)
- **[stage_metrics]** task_metrics::pg_014: {"planner_ms": 4437.59, "sql_generator_ms": 4765.85, "executor_repair_ms": 111.87} (Task: pg_014)
- **[KPI ID]** Producao: 104 (Task: pg_015)
- **[solved_sql]** task_sql::pg_015: question=Qual a diferenca da producao total entre Lote A e Lote B na fazenda Parousia em fevereiro de 2026 (A menos B)? || sql=SELECT l.name AS lote, SUM(m.value) AS soma_producao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND l.name IN ('Lote A', 'Lote B')
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_015)
- **[stage_metrics]** task_metrics::pg_015: {"planner_ms": 4294.98, "sql_generator_ms": 5647.28, "executor_repair_ms": 112.69} (Task: pg_015)
- **[KPI ID]** Producao: 104 (Task: pg_016)
- **[Farm ID]** Parousia: 1 (Task: pg_016)
- **[solved_sql]** task_sql::pg_016: question=Quantas medicoes de Producao existem por lote na fazenda Parousia? || sql=SELECT l.name AS lote, COUNT(*) AS quantidade_medicoes
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
GROUP BY l.name
ORDER BY l.name; (Task: pg_016)
- **[stage_metrics]** task_metrics::pg_016: {"planner_ms": 3819.65, "sql_generator_ms": 4030.28, "executor_repair_ms": 120.37} (Task: pg_016)
- **[KPI ID]** gordura: 104 (Task: pg_017)
- **[KPI ID]** proteina: 105 (Task: pg_017)
- **[KPI ID]** preco_leite: 106 (Task: pg_017)
- **[solved_sql]** task_sql::pg_017: question=Mostre o valor mais recente dos atributos gordura, proteina e preco da tabela dado_complementar. || sql=SELECT DISTINCT ON (dc.atributo)
  dc.atributo,
  dc.value AS valor_mais_recente,
  dc.data_ref AS data_ref
FROM public.dado_complementar dc
WHERE dc.atributo IN ('gordura', 'proteina', 'preco')
ORDER BY dc.atributo, dc.data_ref DESC; (Task: pg_017)
- **[stage_metrics]** task_metrics::pg_017: {"planner_ms": 2933.91, "sql_generator_ms": 2515.87, "executor_repair_ms": 121.01} (Task: pg_017)
- **[Farm ID]** Parousia: 1 (Task: pg_018)
- **[KPI ID]** Producao: 104 (Task: pg_018)
- **[solved_sql]** task_sql::pg_018: question=Mostre a soma mensal de Producao da fazenda Parousia. || sql=SELECT DATE_TRUNC('month', m.date_record)::date AS mes, SUM(m.value) AS soma_producao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
GROUP BY mes
ORDER BY mes; (Task: pg_018)
- **[stage_metrics]** task_metrics::pg_018: {"planner_ms": 3722.09, "sql_generator_ms": 3059.23, "executor_repair_ms": 125.83} (Task: pg_018)
- **[KPI ID]** Producao: 104 (Task: pg_019)
- **[solved_sql]** task_sql::pg_019: question=Pela view mensal, mostre a soma de Producao por lote em fevereiro de 2026. || sql=SELECT lote_name AS lote, month_start AS mes, sum_value AS soma_producao_mes FROM v_lote_kpi_monthly WHERE name_kpi = 'Producao' AND month_start = DATE '2026-02-01' ORDER BY lote_name; (Task: pg_019)
- **[stage_metrics]** task_metrics::pg_019: {"planner_ms": 3795.65, "sql_generator_ms": 4498.11, "executor_repair_ms": 116.19} (Task: pg_019)
- **[KPI ID]** Producao: 104 (Task: pg_020)
- **[solved_sql]** task_sql::pg_020: question=Pela view enriquecida, mostre a media de quality_score de Producao por lote na fazenda Parousia entre janeiro e fevereiro de 2026. || sql=SELECT l.name AS lote, AVG(v.quality_score) AS media_quality_score_producao FROM v_measure_enriched v JOIN farm f ON f.id = v.farm_id JOIN lote l ON l.id = v.lote_id JOIN kpi k ON k.id = v.id_kpi_mea WHERE 1=1 AND f.name = 'Parousia' AND k.name_kpi = 'Producao' AND v.date_record >= DATE '2026-01-01' AND v.date_record < DATE '2026-03-01' GROUP BY l.name ORDER BY l.name; (Task: pg_020)
- **[stage_metrics]** task_metrics::pg_020: {"planner_ms": 4155.58, "sql_generator_ms": 3773.42, "executor_repair_llm_ms": 3087.08, "executor_repair_attempts": 2.0, "executor_repair_ms": 115.34} (Task: pg_020)
- **[KPI ID]** Producao: 104 (Task: pg_001)
- **[Farm ID]** Parousia: 1 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Mostre a produção total da fazenda Parousia em 2026. || sql=SELECT SUM(m.value) AS producao_total_2026
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 3648.68, "sql_generator_ms": 4426.77, "executor_repair_ms": 113.44} (Task: pg_001)
- **[Farm ID]** Parousia: 1 (Task: pg_002)
- **[KPI ID]** Producao: 104 (Task: pg_002)
- **[solved_sql]** task_sql::pg_002: question=Mostre a produção total da fazenda Parousia em janeiro de 2026. || sql=SELECT SUM(m.value) AS total_producao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'; (Task: pg_002)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 3650.34, "sql_generator_ms": 4413.12, "executor_repair_ms": 116.58} (Task: pg_002)
- **[KPI ID]** Producao: 104 (Task: pg_003)
- **[Farm ID]** Parousia: 1 (Task: pg_003)
- **[solved_sql]** task_sql::pg_003: question=Mostre a media de producao por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote, AVG(m.value) AS media_producao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_003)
- **[stage_metrics]** task_metrics::pg_003: {"planner_ms": 4182.07, "sql_generator_ms": 4978.05, "executor_repair_ms": 113.04} (Task: pg_003)
- **[Farm ID]** Parousia: 1 (Task: pg_004)
- **[KPI ID]** Producao: 104 (Task: pg_004)
- **[solved_sql]** task_sql::pg_004: question=Mostre a producao mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS producao_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
ORDER BY l.id, m.date_record DESC; (Task: pg_004)
- **[stage_metrics]** task_metrics::pg_004: {"planner_ms": 3424.51, "sql_generator_ms": 5725.43, "executor_repair_ms": 107.9} (Task: pg_004)
- **[KPI ID]** Producao: 104 (Task: pg_005)
- **[Farm ID]** Parousia: 1 (Task: pg_005)
- **[solved_sql]** task_sql::pg_005: question=Mostre a produção total da fazenda Parousia em fevereiro de 2026. || sql=SELECT SUM(m.value) AS producao_total
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_005)
- **[stage_metrics]** task_metrics::pg_005: {"planner_ms": 3657.58, "sql_generator_ms": 2766.18, "executor_repair_ms": 100.44} (Task: pg_005)
- **[Farm ID]** Parousia: 1 (Task: pg_006)
- **[KPI ID]** consumo_medio: 108 (Task: pg_006)
- **[solved_sql]** task_sql::pg_006: question=Qual lote teve a maior media de consumo_medio na fazenda Parousia em fevereiro de 2026? || sql=SELECT m.value, f.name AS farm_name, k.name_kpi, l.name AS lote_name, m.date_record
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'consumo_medio'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
LIMIT 5; (Task: pg_006)
- **[stage_metrics]** task_metrics::pg_006: {"planner_ms": 4046.93, "sql_generator_ms": 5446.21, "executor_repair_ms": 106.58} (Task: pg_006)
- **[KPI ID]** Feed Cost: 118 (Task: pg_007)
- **[Farm ID]** Parousia: 1 (Task: pg_007)
- **[solved_sql]** task_sql::pg_007: question=Mostre a media de Feed Cost por lote na fazenda Parousia em janeiro de 2026. || sql=SELECT l.name AS lote, AVG(m.value) AS media_feed_cost
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Cost'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_007)
- **[stage_metrics]** task_metrics::pg_007: {"planner_ms": 4218.86, "sql_generator_ms": 5044.99, "executor_repair_ms": 115.68} (Task: pg_007)
- **[KPI ID]** DEL: 104 (Task: pg_008)
- **[Farm ID]** Parousia: 1 (Task: pg_008)
- **[Lote ID]** Lote D: 20 (Task: pg_008)
- **[solved_sql]** task_sql::pg_008: question=Mostre o DEL mais recente do lote D da fazenda Parousia. || sql=SELECT m.value AS del_mais_recente,
       m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote D'
  AND k.name_kpi = 'DEL'
ORDER BY m.date_record DESC
LIMIT 1; (Task: pg_008)
- **[stage_metrics]** task_metrics::pg_008: {"planner_ms": 3674.17, "sql_generator_ms": 2798.19, "executor_repair_ms": 108.77} (Task: pg_008)
- **[KPI ID]** Feed Efficiency: 118 (Task: pg_009)
- **[solved_sql]** task_sql::pg_009: question=Mostre a media de Feed Efficiency por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote, AVG(m.value) AS media_feed_efficiency
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Efficiency'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_009)
- **[stage_metrics]** task_metrics::pg_009: {"planner_ms": 4286.85, "sql_generator_ms": 4799.19, "executor_repair_ms": 116.97} (Task: pg_009)
- **[KPI ID]** Marmitas: 117 (Task: pg_010)
- **[Farm ID]** Parousia: 1 (Task: pg_010)
- **[Lote ID]** Lote C: 19 (Task: pg_010)
- **[solved_sql]** task_sql::pg_010: question=Mostre o total de Marmitas do lote C da fazenda Parousia em janeiro e fevereiro de 2026. || sql=SELECT SUM(m.value) AS total_marmitas
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote C'
  AND k.name_kpi = 'Marmitas'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_010)
- **[stage_metrics]** task_metrics::pg_010: {"planner_ms": 4220.21, "sql_generator_ms": 4719.66, "executor_repair_ms": 166.84} (Task: pg_010)
- **[KPI ID]** preco_leite: 106 (Task: pg_011)
- **[Farm ID]** Parousia: 1 (Task: pg_011)
- **[solved_sql]** task_sql::pg_011: question=Mostre o preco_leite mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS preco_leite_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'preco_leite'
ORDER BY l.id, m.date_record DESC; (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_011: {"planner_ms": 3442.59, "sql_generator_ms": 5258.53, "executor_repair_ms": 110.04} (Task: pg_011)
- **[KPI ID]** vaca_mastite: 107 (Task: pg_012)
- **[Farm ID]** Parousia: 1 (Task: pg_012)
- **[solved_sql]** task_sql::pg_012: question=Utilizando o valor mais recente por lote, mostre o total de vaca_mastite na fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS vaca_mastite_total,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'vaca_mastite'
ORDER BY l.id, m.date_record DESC; (Task: pg_012)
- **[stage_metrics]** task_metrics::pg_012: {"planner_ms": 3491.93, "sql_generator_ms": 2857.33, "executor_repair_ms": 114.47} (Task: pg_012)
- **[KPI ID]** fat: 104 (Task: pg_013)
- **[KPI ID]** pro: 105 (Task: pg_013)
- **[Farm ID]** Parousia: 1 (Task: pg_013)
- **[solved_sql]** task_sql::pg_013: question=Mostre as medias de gordura (fat) e proteina (pro) por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote, AVG(CASE WHEN k.name_kpi = 'fat' THEN m.value END) AS media_gordura,
       AVG(CASE WHEN k.name_kpi = 'pro' THEN m.value END) AS media_proteina
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi IN ('fat', 'pro')
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_013: {"planner_ms": 4260.37, "sql_generator_ms": 5338.3, "executor_repair_ms": 114.4} (Task: pg_013)
- **[KPI ID]** Total Feed Cost: 106 (Task: pg_014)
- **[Farm ID]** Parousia: 1 (Task: pg_014)
- **[solved_sql]** task_sql::pg_014: question=Liste os 3 maiores valores de Total Feed Cost da fazenda Parousia em fevereiro de 2026. || sql=SELECT m.value, l.name AS lote_name, m.date_record
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi IN ('Feed Cost', 'Total Feed Cost')
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
ORDER BY m.value DESC
LIMIT 3; (Task: pg_014)
- **[stage_metrics]** task_metrics::pg_014: {"planner_ms": 4405.86, "sql_generator_ms": 4846.84, "executor_repair_ms": 111.01} (Task: pg_014)
- **[KPI ID]** Producao: 104 (Task: pg_015)
- **[solved_sql]** task_sql::pg_015: question=Qual a diferenca da producao total entre Lote A e Lote B na fazenda Parousia em fevereiro de 2026 (A menos B)? || sql=SELECT l.name AS lote, SUM(m.value) AS soma_producao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND l.name IN ('Lote A', 'Lote B')
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_015)
- **[stage_metrics]** task_metrics::pg_015: {"planner_ms": 4359.24, "sql_generator_ms": 5679.98, "executor_repair_ms": 114.29} (Task: pg_015)
- **[KPI ID]** Producao: 104 (Task: pg_016)
- **[Farm ID]** Parousia: 1 (Task: pg_016)
- **[solved_sql]** task_sql::pg_016: question=Quantas medicoes de Producao existem por lote na fazenda Parousia? || sql=SELECT l.name AS lote, COUNT(m.id) AS quantidade_medicoes
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
GROUP BY l.name
ORDER BY l.name; (Task: pg_016)
- **[stage_metrics]** task_metrics::pg_016: {"planner_ms": 3597.05, "sql_generator_ms": 2591.61, "executor_repair_ms": 114.44} (Task: pg_016)
- **[KPI ID]** gordura: 104 (Task: pg_017)
- **[KPI ID]** proteina: 105 (Task: pg_017)
- **[KPI ID]** preco_leite: 106 (Task: pg_017)
- **[solved_sql]** task_sql::pg_017: question=Mostre o valor mais recente dos atributos gordura, proteina e preco da tabela dado_complementar. || sql=SELECT DISTINCT ON (dc.atributo)
  dc.atributo,
  dc.value AS valor_mais_recente,
  dc.data_ref
FROM public.dado_complementar dc
WHERE dc.atributo IN ('gordura', 'proteina', 'preco')
ORDER BY dc.atributo, dc.data_ref DESC; (Task: pg_017)
- **[stage_metrics]** task_metrics::pg_017: {"planner_ms": 2959.13, "sql_generator_ms": 2580.5, "executor_repair_ms": 116.47} (Task: pg_017)
- **[Farm ID]** Parousia: 1 (Task: pg_018)
- **[KPI ID]** Producao: 104 (Task: pg_018)
- **[solved_sql]** task_sql::pg_018: question=Mostre a soma mensal de Producao da fazenda Parousia. || sql=SELECT DATE_TRUNC('month', m.date_record)::date AS mes, SUM(m.value) AS soma_producao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
GROUP BY mes
ORDER BY mes; (Task: pg_018)
- **[stage_metrics]** task_metrics::pg_018: {"planner_ms": 3635.67, "sql_generator_ms": 2846.99, "executor_repair_ms": 119.25} (Task: pg_018)
- **[KPI ID]** Producao: 104 (Task: pg_019)
- **[solved_sql]** task_sql::pg_019: question=Pela view mensal, mostre a soma de Producao por lote em fevereiro de 2026. || sql=SELECT lote_name AS lote, month_start AS mes, sum_value AS soma_producao_mes FROM v_lote_kpi_monthly WHERE name_kpi = 'Producao' AND month_start = DATE '2026-02-01' ORDER BY lote_name; (Task: pg_019)
- **[stage_metrics]** task_metrics::pg_019: {"planner_ms": 3728.85, "sql_generator_ms": 5580.65, "executor_repair_ms": 124.17} (Task: pg_019)
- **[KPI ID]** Producao: 104 (Task: pg_020)
- **[Farm ID]** Parousia: 1 (Task: pg_020)
- **[solved_sql]** task_sql::pg_020: question=Pela view enriquecida, mostre a media de quality_score de Producao por lote na fazenda Parousia entre janeiro e fevereiro de 2026. || sql=SELECT l.name AS lote, AVG(v.quality_score) AS media_quality_score_producao FROM v_measure_enriched v JOIN farm f ON f.id = v.farm_id JOIN lote l ON l.id = v.lote_id JOIN kpi k ON k.id = v.id_kpi_mea WHERE 1=1 AND f.name = 'Parousia' AND k.name_kpi = 'Producao' AND v.date_record >= DATE '2026-01-01' AND v.date_record < DATE '2026-03-01' GROUP BY l.name ORDER BY l.name; (Task: pg_020)
- **[stage_metrics]** task_metrics::pg_020: {"planner_ms": 4173.04, "sql_generator_ms": 4327.51, "executor_repair_ms": 109.96} (Task: pg_020)
- **[Farm ID]** Parousia: 1 (Task: pg_001)
- **[KPI ID]** Producao: 104 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Mostre a produção total da fazenda Parousia em 2026. || sql=SELECT SUM(m.value) AS producao_total_2026
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 3728.27, "sql_generator_ms": 4331.89, "executor_repair_ms": 103.81} (Task: pg_001)
- **[KPI ID]** Producao: 104 (Task: pg_002)
- **[Farm ID]** Parousia: 1 (Task: pg_002)
- **[solved_sql]** task_sql::pg_002: question=Mostre a produção total da fazenda Parousia em janeiro de 2026. || sql=SELECT SUM(m.value) AS total_producao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'; (Task: pg_002)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 3829.47, "sql_generator_ms": 4567.54, "executor_repair_ms": 111.71} (Task: pg_002)
- **[Farm ID]** Parousia: 1 (Task: pg_003)
- **[KPI ID]** Producao: 104 (Task: pg_003)
- **[solved_sql]** task_sql::pg_003: question=Mostre a media de producao por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote, AVG(m.value) AS media_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_003)
- **[stage_metrics]** task_metrics::pg_003: {"planner_ms": 4231.38, "sql_generator_ms": 4737.24, "executor_repair_ms": 105.96} (Task: pg_003)
- **[KPI ID]** Producao: 104 (Task: pg_004)
- **[Farm ID]** Parousia: 1 (Task: pg_004)
- **[solved_sql]** task_sql::pg_004: question=Mostre a producao mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS producao_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
ORDER BY l.id, m.date_record DESC; (Task: pg_004)
- **[stage_metrics]** task_metrics::pg_004: {"planner_ms": 3411.15, "sql_generator_ms": 5598.7, "executor_repair_ms": 106.12} (Task: pg_004)
- **[Farm ID]** Parousia: 1 (Task: pg_005)
- **[KPI ID]** Producao: 104 (Task: pg_005)
- **[solved_sql]** task_sql::pg_005: question=Mostre a produção total da fazenda Parousia em fevereiro de 2026. || sql=SELECT SUM(m.value) AS producao_total_fev
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_005)
- **[stage_metrics]** task_metrics::pg_005: {"planner_ms": 3826.05, "sql_generator_ms": 2762.93, "executor_repair_ms": 121.01} (Task: pg_005)
- **[Farm ID]** Parousia: 1 (Task: pg_006)
- **[solved_sql]** task_sql::pg_006: question=Qual lote teve a maior media de consumo_medio na fazenda Parousia em fevereiro de 2026? || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_consumo_medio
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'consumo_medio'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY media_consumo_medio DESC
LIMIT 1; (Task: pg_006)
- **[stage_metrics]** task_metrics::pg_006: {"planner_ms": 4362.84, "sql_generator_ms": 3122.24, "executor_repair_ms": 123.7} (Task: pg_006)
- **[KPI ID]** Feed Cost: 117 (Task: pg_007)
- **[Farm ID]** Parousia: 1 (Task: pg_007)
- **[solved_sql]** task_sql::pg_007: question=Mostre a media de Feed Cost por lote na fazenda Parousia em janeiro de 2026. || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_feed_cost
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Cost'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_007)
- **[stage_metrics]** task_metrics::pg_007: {"planner_ms": 4286.9, "sql_generator_ms": 2973.38, "executor_repair_ms": 119.48} (Task: pg_007)
- **[KPI ID]** DEL: 104 (Task: pg_008)
- **[Farm ID]** Parousia: 1 (Task: pg_008)
- **[Lote ID]** Lote D: 20 (Task: pg_008)
- **[solved_sql]** task_sql::pg_008: question=Mostre o DEL mais recente do lote D da fazenda Parousia. || sql=SELECT m.value AS del_mais_recente,
       m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote D'
  AND k.name_kpi = 'DEL'
ORDER BY m.date_record DESC
LIMIT 1; (Task: pg_008)
- **[stage_metrics]** task_metrics::pg_008: {"planner_ms": 3526.52, "sql_generator_ms": 2788.83, "executor_repair_ms": 110.49} (Task: pg_008)
- **[KPI ID]** Feed Efficiency: 117 (Task: pg_009)
- **[Farm ID]** Parousia: 1 (Task: pg_009)
- **[solved_sql]** task_sql::pg_009: question=Mostre a media de Feed Efficiency por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT 
  l.name AS lote,
  AVG(m.value) AS media_feed_efficiency
FROM 
  public.measure m
JOIN 
  public.farm f ON f.id = m.farm_id
JOIN 
  public.kpi k ON k.id = m.id_kpi_mea
JOIN 
  public.lote l ON l.id = m.lote_id
WHERE 
  f.name = 'Parousia'
  AND k.name_kpi = 'Feed Efficiency'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY 
  l.name
ORDER BY 
  l.name; (Task: pg_009)
- **[stage_metrics]** task_metrics::pg_009: {"planner_ms": 4307.97, "sql_generator_ms": 3198.34, "executor_repair_ms": 116.67} (Task: pg_009)
- **[KPI ID]** Marmitas: 118 (Task: pg_010)
- **[Farm ID]** Parousia: 1 (Task: pg_010)
- **[Lote ID]** Lote C: 19 (Task: pg_010)
- **[solved_sql]** task_sql::pg_010: question=Mostre o total de Marmitas do lote C da fazenda Parousia em janeiro e fevereiro de 2026. || sql=SELECT SUM(m.value) AS total_marmitas
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote C'
  AND k.name_kpi = 'Marmitas'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_010)
- **[stage_metrics]** task_metrics::pg_010: {"planner_ms": 4061.57, "sql_generator_ms": 5380.22, "executor_repair_ms": 111.39} (Task: pg_010)
- **[KPI ID]** preco_leite: 106 (Task: pg_011)
- **[Farm ID]** Parousia: 1 (Task: pg_011)
- **[solved_sql]** task_sql::pg_011: question=Mostre o preco_leite mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS preco_leite_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'preco_leite'
ORDER BY l.id, m.date_record DESC; (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_011: {"planner_ms": 3629.27, "sql_generator_ms": 4854.02, "executor_repair_ms": 117.0} (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_012: {"planner_ms": 3300.07, "sql_generator_ms": 5145.09, "executor_repair_llm_ms": 2605.2, "executor_repair_attempts": 2.0, "executor_repair_ms": 6094.8} (Task: pg_012)
- **[KPI ID]** fat: 104 (Task: pg_013)
- **[KPI ID]** pro: 105 (Task: pg_013)
- **[Farm ID]** Parousia: 1 (Task: pg_013)
- **[solved_sql]** task_sql::pg_013: question=Mostre as medias de gordura (fat) e proteina (pro) por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote, AVG(CASE WHEN k.name_kpi = 'fat' THEN m.value END) AS media_gordura, AVG(CASE WHEN k.name_kpi = 'pro' THEN m.value END) AS media_proteina
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi IN ('fat', 'pro')
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_013: {"planner_ms": 4291.98, "sql_generator_ms": 5170.69, "executor_repair_ms": 119.96} (Task: pg_013)
- **[KPI ID]** Total Feed Cost: 12345.67 (Task: pg_014)
- **[Farm ID]** Parousia: 1 (Task: pg_014)
- **[solved_sql]** task_sql::pg_014: question=Liste os 3 maiores valores de Total Feed Cost da fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote,
       m.date_record AS data_registro,
       m.value AS total_feed_cost
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Total Feed Cost'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
ORDER BY m.value DESC
LIMIT 3; (Task: pg_014)
- **[stage_metrics]** task_metrics::pg_014: {"planner_ms": 4268.41, "sql_generator_ms": 3079.28, "executor_repair_ms": 119.27} (Task: pg_014)
- **[KPI ID]** Producao: 104 (Task: pg_015)
- **[Farm ID]** Parousia: 1 (Task: pg_015)
- **[Lote ID]** Lote A: 17 (Task: pg_015)
- **[Lote ID]** Lote B: 18 (Task: pg_015)
- **[solved_sql]** task_sql::pg_015: question=Qual a diferenca da producao total entre Lote A e Lote B na fazenda Parousia em fevereiro de 2026 (A menos B)? || sql=WITH prod AS (
  SELECT l.name AS lote,
         SUM(m.value) AS soma_producao
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  JOIN public.lote l ON l.id = m.lote_id
  WHERE f.name = 'Parousia'
    AND k.name_kpi = 'Producao'
    AND l.name IN ('Lote A', 'Lote B')
    AND m.date_record >= DATE '2026-02-01'
    AND m.date_record < DATE '2026-03-01'
  GROUP BY l.name
)
SELECT MAX(CASE WHEN lote = 'Lote A' THEN soma_producao END)
       - MAX(CASE WHEN lote = 'Lote B' THEN soma_producao END) AS diferenca_a_menos_b
FROM prod; (Task: pg_015)
- **[stage_metrics]** task_metrics::pg_015: {"planner_ms": 4291.01, "sql_generator_ms": 5764.39, "executor_repair_ms": 177.25} (Task: pg_015)
- **[KPI ID]** Producao: 104 (Task: pg_016)
- **[Farm ID]** Parousia: 1 (Task: pg_016)
- **[solved_sql]** task_sql::pg_016: question=Quantas medicoes de Producao existem por lote na fazenda Parousia? || sql=SELECT l.name AS lote, COUNT(*) AS quantidade_medicoes
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
GROUP BY l.name
ORDER BY l.name; (Task: pg_016)
- **[stage_metrics]** task_metrics::pg_016: {"planner_ms": 3498.91, "sql_generator_ms": 4009.07, "executor_repair_ms": 117.1} (Task: pg_016)
- **[KPI ID]** gordura: fat (Task: pg_017)
- **[KPI ID]** proteina: pro (Task: pg_017)
- **[KPI ID]** preco: preco_leite (Task: pg_017)
- **[solved_sql]** task_sql::pg_017: question=Mostre o valor mais recente dos atributos gordura, proteina e preco da tabela dado_complementar. || sql=SELECT DISTINCT ON (atributo) atributo, value, data_ref
FROM dado_complementar
WHERE atributo IN ('gordura', 'proteina', 'preco')
ORDER BY atributo, data_ref DESC; (Task: pg_017)
- **[stage_metrics]** task_metrics::pg_017: {"planner_ms": 3095.92, "sql_generator_ms": 4158.42, "executor_repair_ms": 114.3} (Task: pg_017)
- **[Farm ID]** Parousia: 1 (Task: pg_018)
- **[KPI ID]** Producao: 104 (Task: pg_018)
- **[solved_sql]** task_sql::pg_018: question=Mostre a soma mensal de Producao da fazenda Parousia. || sql=SELECT 
  DATE_TRUNC('month', m.date_record)::date AS data,
  SUM(m.value) AS soma_producao
FROM 
  public.measure m
JOIN 
  public.kpi k ON k.id = m.id_kpi_mea
JOIN 
  public.farm f ON f.id = m.farm_id
WHERE 
  f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
GROUP BY 
  DATE_TRUNC('month', m.date_record)::date
ORDER BY 
  data; (Task: pg_018)
- **[stage_metrics]** task_metrics::pg_018: {"planner_ms": 3611.87, "sql_generator_ms": 2779.29, "executor_repair_ms": 117.79} (Task: pg_018)
- **[KPI ID]** Producao: 104 (Task: pg_019)
- **[solved_sql]** task_sql::pg_019: question=Pela view mensal, mostre a soma de Producao por lote em fevereiro de 2026. || sql=SELECT lote_name AS lote, month_start AS mes, sum_value AS soma_producao_mes FROM v_lote_kpi_monthly WHERE name_kpi = 'Producao' AND month_start = DATE '2026-02-01' ORDER BY lote_name; (Task: pg_019)
- **[stage_metrics]** task_metrics::pg_019: {"planner_ms": 3719.76, "sql_generator_ms": 4259.48, "executor_repair_ms": 118.21} (Task: pg_019)
- **[KPI ID]** Producao: 104 (Task: pg_020)
- **[Farm ID]** Parousia: 1 (Task: pg_020)
- **[solved_sql]** task_sql::pg_020: question=Pela view enriquecida, mostre a media de quality_score de Producao por lote na fazenda Parousia entre janeiro e fevereiro de 2026. || sql=SELECT l.name AS lote, AVG(v.quality_score) AS media_quality_score_producao FROM v_measure_enriched v JOIN farm f ON f.id = v.farm_id JOIN lote l ON l.id = v.lote_id JOIN kpi k ON k.id = v.id_kpi_mea WHERE 1=1 AND f.name = 'Parousia' AND k.name_kpi = 'Producao' AND v.date_record >= DATE '2026-01-01' AND v.date_record < DATE '2026-03-01' GROUP BY l.name ORDER BY l.name; (Task: pg_020)
- **[stage_metrics]** task_metrics::pg_020: {"planner_ms": 4442.3, "sql_generator_ms": 6381.64, "executor_repair_ms": 109.98} (Task: pg_020)
- **[Farm ID]** Parousia: 1 (Task: pg_001)
- **[KPI ID]** Producao: 104 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Quais foram os valores de produção do Lote A da fazenda Parousia entre 1 e 7 de janeiro de 2026, mostrando dia e valor? || sql=SELECT m.date_record AS dia, m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote A'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-01-08'; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 4113.56, "sql_generator_ms": 4724.44, "executor_repair_ms": 120.93} (Task: pg_001)
- **[Farm ID]** Parousia: 1 (Task: pg_002)
- **[Lote ID]** Lote C: 19 (Task: pg_002)
- **[solved_sql]** task_sql::pg_002: question=Mostre os registros de consumo do Lote C da fazenda Parousia no mês de fevereiro de 2026, com dia e valor. || sql=SELECT l.name AS lote, m.date_record AS data, m.value AS valor
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE l.name = 'Lote C'
  AND k.name_kpi = 'Consumo'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
LIMIT 5; (Task: pg_002)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 3557.06, "sql_generator_ms": 4644.07, "executor_repair_ms": 117.1} (Task: pg_002)
- **[Lote ID]** Lote E: 19 (Task: pg_003)
- **[Farm ID]** Parousia: 1 (Task: pg_003)
- **[solved_sql]** task_sql::pg_003: question=Qual foi o maior valor diário de receita do leite no Lote E da fazenda Parousia em fevereiro de 2026? || sql=SELECT MAX(m.value) AS maior_valor_diario_receita
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote E'
  AND k.name_kpi = 'Receita do Leite'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_003)
- **[stage_metrics]** task_metrics::pg_003: {"planner_ms": 4149.64, "sql_generator_ms": 6125.14, "executor_repair_ms": 112.45} (Task: pg_003)
- **[Farm ID]** Parousia: 1 (Task: pg_004)
- **[Lote ID]** Lote B: 18 (Task: pg_004)
- **[solved_sql]** task_sql::pg_004: question=Liste os dias em que o preço do leite ficou acima de 2,0 no Lote B da fazenda Parousia em janeiro de 2026. || sql=SELECT m.date_record, f.name AS farm_name, l.name AS lote_name, k.name_kpi, m.value
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote B'
  AND k.name_kpi = 'Preço do Leite'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
  AND m.value > 2.0
LIMIT 5; (Task: pg_004)
- **[stage_metrics]** task_metrics::pg_004: {"planner_ms": 3842.93, "sql_generator_ms": 5244.01, "executor_repair_llm_ms": 3040.06, "executor_repair_attempts": 4.0, "executor_repair_ms": 12503.57, "executor_empty_accepted": 1.0} (Task: pg_004)
- **[Lote ID]** Lote A: 17 (Task: pg_005)
- **[Lote ID]** Lote B: 18 (Task: pg_005)
- **[Lote ID]** Lote C: 19 (Task: pg_005)
- **[Lote ID]** Lote E: 20 (Task: pg_005)
- **[solved_sql]** task_sql::pg_005: question=Entre os lotes A, B, C e E da fazenda Parousia, qual teve o maior valor de produção em todo fevereiro de 2026? || sql=SELECT 
    l.name AS lote,
    m.date_record AS data_registro,
    SUM(m.value) AS total_producao
FROM 
    public.measure m
JOIN 
    public.farm f ON f.id = m.farm_id
JOIN 
    public.kpi k ON k.id = m.id_kpi_mea
JOIN 
    public.lote l ON l.id = m.lote_id
WHERE 
    f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND l.name IN ('Lote A', 'Lote B', 'Lote C', 'Lote E')
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY 
    l.name, m.date_record
ORDER BY 
    total_producao DESC
LIMIT 1; (Task: pg_005)
- **[stage_metrics]** task_metrics::pg_005: {"planner_ms": 4531.94, "sql_generator_ms": 3430.47, "executor_repair_llm_ms": 3188.13, "executor_repair_attempts": 1.0, "executor_repair_ms": 3362.71} (Task: pg_005)
- **[KPI ID]** Producao: 104 (Task: pg_006)
- **[Farm ID]** Parousia: 1 (Task: pg_006)
- **[solved_sql]** task_sql::pg_006: question=Qual é o valor mais recente de produção de cada lote da fazenda Parousia? || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS valor_producao_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
ORDER BY l.id, m.date_record DESC; (Task: pg_006)
- **[stage_metrics]** task_metrics::pg_006: {"planner_ms": 3479.48, "sql_generator_ms": 5368.87, "executor_repair_ms": 107.8} (Task: pg_006)
- **[KPI ID]** Consumo: 105 (Task: pg_007)
- **[Farm ID]** Parousia: 1 (Task: pg_007)
- **[Lote ID]** Lote A: 17 (Task: pg_007)
- **[Lote ID]** Lote C: 19 (Task: pg_007)
- **[Lote ID]** Lote E: 21 (Task: pg_007)
- **[solved_sql]** task_sql::pg_007: question=Qual foi o último valor de consumo registrado nos lotes A, C e E da fazenda Parousia? || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS valor,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name IN ('Lote A', 'Lote C', 'Lote E')
  AND k.name_kpi = 'Consumo'
ORDER BY l.id, m.date_record DESC; (Task: pg_007)
- **[stage_metrics]** task_metrics::pg_007: {"planner_ms": 4083.09, "sql_generator_ms": 2890.04, "executor_repair_ms": 122.3} (Task: pg_007)
- **[Farm ID]** Parousia: 1 (Task: pg_008)
- **[solved_sql]** task_sql::pg_008: question=No cenário mais recente da fazenda Parousia, quais lotes estão com valor zero para algum indicador? || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS valor,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.farm f ON f.id = m.farm_id
WHERE f.name LIKE '%Parousia%'
AND m.value = 0
ORDER BY l.id, m.date_record DESC; (Task: pg_008)
- **[stage_metrics]** task_metrics::pg_008: {"planner_ms": 3137.02, "sql_generator_ms": 4013.14, "executor_repair_llm_ms": 2304.37, "executor_repair_attempts": 1.0, "executor_repair_ms": 2528.86} (Task: pg_008)
- **[stage_metrics]** task_metrics::pg_009: {"planner_ms": 3485.03, "sql_generator_ms": 4860.85, "executor_repair_llm_ms": 2593.41, "executor_repair_attempts": 2.0, "executor_repair_ms": 5351.12} (Task: pg_009)
- **[Lote ID]** Lote A: 17 (Task: pg_010)
- **[Farm ID]** Parousia: 1 (Task: pg_010)
- **[solved_sql]** task_sql::pg_010: question=Mostre o último valor de gordura e proteína do Lote A da fazenda Parousia. || sql=SELECT DISTINCT ON (m.lote_id)
  m.value AS valor,
  m.date_record AS data
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote A'
  AND k.name_kpi IN ('fat', 'pro')
ORDER BY m.lote_id, m.date_record DESC; (Task: pg_010)
- **[stage_metrics]** task_metrics::pg_010: {"planner_ms": 3432.92, "sql_generator_ms": 2863.12, "executor_repair_ms": 115.87} (Task: pg_010)
- **[KPI ID]** Producao: 104 (Task: pg_011)
- **[Farm ID]** Parousia: 1 (Task: pg_011)
- **[solved_sql]** task_sql::pg_011: question=Qual foi o total mensal de produção por lote da fazenda Parousia em janeiro e fevereiro de 2026? || sql=SELECT l.name AS lote,
       DATE_TRUNC('month', m.date_record)::date AS mes,
       SUM(m.value) AS total_producao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'
GROUP BY l.name, mes
ORDER BY mes; (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_011: {"planner_ms": 4384.22, "sql_generator_ms": 5099.48, "executor_repair_ms": 105.2} (Task: pg_011)
- **[Farm ID]** Parousia: 1 (Task: pg_012)
- **[Lote ID]** Lote B: 18 (Task: pg_012)
- **[KPI ID]** Consumo: 105 (Task: pg_012)
- **[solved_sql]** task_sql::pg_012: question=Como ficou a média mensal de consumo do Lote B da fazenda Parousia em janeiro e fevereiro de 2026? || sql=SELECT DATE_TRUNC('month', m.date_record)::date AS mes,
       AVG(m.value) AS media_consumo
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote B'
  AND k.name_kpi = 'Consumo'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'
GROUP BY mes
ORDER BY mes; (Task: pg_012)
- **[stage_metrics]** task_metrics::pg_012: {"planner_ms": 4280.62, "sql_generator_ms": 3097.86, "executor_repair_ms": 119.71} (Task: pg_012)
- **[Farm ID]** Parousia: 1 (Task: pg_013)
- **[KPI ID]** Feed Cost: 106 (Task: pg_013)
- **[solved_sql]** task_sql::pg_013: question=Em fevereiro de 2026 na fazenda Parousia, qual lote teve a maior média de custo de alimentação? || sql=SELECT m.id, m.date_record, m.value, f.name AS farm_name, l.name AS lote_name, k.name_kpi
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Custo de Alimentação'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
LIMIT 5; (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_013: {"planner_ms": 4184.33, "sql_generator_ms": 6968.98, "executor_repair_llm_ms": 2882.6, "executor_repair_attempts": 4.0, "executor_repair_ms": 12438.74, "executor_empty_accepted": 1.0} (Task: pg_013)
- **[KPI ID]** Animais: 103 (Task: pg_014)
- **[Farm ID]** Parousia: 1 (Task: pg_014)
- **[solved_sql]** task_sql::pg_014: question=Quantos registros mensais entraram no cálculo de animais por lote em janeiro de 2026 na fazenda Parousia? || sql=SELECT l.name AS lote,
       m.date_record AS data_registro,
       COUNT(m.id) AS total_registros
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Animais'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
GROUP BY l.name, m.date_record
ORDER BY m.date_record; (Task: pg_014)
- **[stage_metrics]** task_metrics::pg_014: {"planner_ms": 4202.38, "sql_generator_ms": 5055.14, "executor_repair_ms": 108.72} (Task: pg_014)
- **[Lote ID]** Lote C: 19 (Task: pg_015)
- **[Lote ID]** Lote E: 20 (Task: pg_015)
- **[solved_sql]** task_sql::pg_015: question=Compare o total mensal de consumo médio entre Lote C e Lote E em fevereiro de 2026 na fazenda Parousia. || sql=SELECT l.name AS lote,
       DATE_TRUNC('month', m.date_record)::date AS mes,
       SUM(m.value) AS total_consumo_mensal
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'consumo_medio'
  AND l.name IN ('Lote C', 'Lote E')
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name, mes
ORDER BY mes; (Task: pg_015)
- **[stage_metrics]** task_metrics::pg_015: {"planner_ms": 4637.34, "sql_generator_ms": 3292.57, "executor_repair_llm_ms": 3405.36, "executor_repair_attempts": 2.0, "executor_repair_ms": 101.38} (Task: pg_015)
- **[KPI ID]** Producao: 104 (Task: pg_016)
- **[Farm ID]** Parousia: 1 (Task: pg_016)
- **[solved_sql]** task_sql::pg_016: question=Quais foram os 3 maiores registros de produção em fevereiro de 2026 na fazenda Parousia? || sql=SELECT l.name AS lote,
       m.date_record AS data_registro,
       m.value AS total_producao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
ORDER BY m.value DESC
LIMIT 3; (Task: pg_016)
- **[stage_metrics]** task_metrics::pg_016: {"planner_ms": 3972.59, "sql_generator_ms": 3051.34, "executor_repair_ms": 126.36} (Task: pg_016)
- **[farm_id]** Parousia: 1 (Task: pg_017)
- **[id_kpi_mea]** Cow Feed Cost: 107 (Task: pg_017)
- **[solved_sql]** task_sql::pg_017: question=Quem liderou o ranking de custo de alimentação em janeiro de 2026 na fazenda Parousia? || sql=SELECT m.lote_id, SUM(m.value) AS total_custo_alimentacao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Custo de Alimentação'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
GROUP BY m.lote_id
ORDER BY total_custo_alimentacao DESC; (Task: pg_017)
- **[stage_metrics]** task_metrics::pg_017: {"planner_ms": 4192.49, "sql_generator_ms": 6390.53, "executor_repair_llm_ms": 2781.39, "executor_repair_attempts": 4.0, "executor_repair_ms": 11395.06, "executor_empty_accepted": 1.0} (Task: pg_017)
- **[farm_id]** Parousia: 1 (Task: pg_018)
- **[kpi_id]** DEL: 103 (Task: pg_018)
- **[solved_sql]** task_sql::pg_018: question=Mostre os 5 maiores valores de DEL em janeiro de 2026 na fazenda Parousia, com lote e dia. || sql=SELECT m.value, m.date_record, l.name AS lote_name
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE k.name_kpi = 'DEL'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
  AND l.name = 'Parousia'
ORDER BY m.value DESC
LIMIT 5; (Task: pg_018)
- **[stage_metrics]** task_metrics::pg_018: {"planner_ms": 3646.02, "sql_generator_ms": 3114.21, "executor_repair_llm_ms": 2706.02, "executor_repair_attempts": 4.0, "executor_repair_ms": 10745.3, "executor_empty_accepted": 1.0} (Task: pg_018)
- **[Lote ID]** Lote E: 19 (Task: pg_019)
- **[Lote ID]** Lote C: 17 (Task: pg_019)
- **[solved_sql]** task_sql::pg_019: question=No mês de fevereiro de 2026, qual lote teve o maior registro de consumo médio na fazenda Parousia? || sql=SELECT m.date_record, f.name AS farm_name, k.name_kpi, l.name AS lote_name, m.value
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'consumo_medio'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
LIMIT 5; (Task: pg_019)
- **[stage_metrics]** task_metrics::pg_019: {"planner_ms": 4419.1, "sql_generator_ms": 5488.0, "executor_repair_ms": 112.57} (Task: pg_019)
- **[KPI ID]** Producao: 104 (Task: pg_020)
- **[farm_id]** Parousia: 1 (Task: pg_020)
- **[solved_sql]** task_sql::pg_020: question=Para produção em fevereiro de 2026 na fazenda Parousia, mostre os três primeiros colocados do ranking mensal. || sql=SELECT l.name AS lote,
       m.date_record AS data_registro,
       SUM(m.value) AS total_producao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name, m.date_record
ORDER BY total_producao DESC
LIMIT 3; (Task: pg_020)
- **[stage_metrics]** task_metrics::pg_020: {"planner_ms": 4352.48, "sql_generator_ms": 3143.63, "executor_repair_ms": 104.11} (Task: pg_020)
- **[farm_id]** Parousia: 1 (Task: pg_021)
- **[KPI ID]** Producao: 104 (Task: pg_021)
- **[solved_sql]** task_sql::pg_021: question=Qual foi a média da nota de qualidade da produção por lote na fazenda Parousia em fevereiro de 2026? || sql=SELECT l.name AS lote, AVG(m.value) AS media_nota_qualidade
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_021)
- **[stage_metrics]** task_metrics::pg_021: {"planner_ms": 4250.3, "sql_generator_ms": 5498.34, "executor_repair_ms": 115.24} (Task: pg_021)
- **[KPI ID]** Producao: 104 (Task: pg_001)
- **[farm_id]** Parousia: 1 (Task: pg_001)
- **[lote_id]** Lote A: 17 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Quais foram os valores de produção do Lote A da fazenda Parousia entre 1 e 7 de janeiro de 2026, mostrando dia e valor? || sql=SELECT m.date_record AS dia, m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote A'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-01-08'; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 3851.9, "sql_generator_ms": 4596.52, "executor_repair_ms": 125.73} (Task: pg_001)
- **[lote_id]** Lote C: 19 (Task: pg_002)
- **[farm_id]** Parousia: 1 (Task: pg_002)
- **[solved_sql]** task_sql::pg_002: question=Mostre os registros de consumo do Lote C da fazenda Parousia no mês de fevereiro de 2026, com dia e valor. || sql=SELECT m.date_record AS data,
       m.value AS valor
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE l.name = 'Lote C'
  AND k.name_kpi = 'Consumo'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_002)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 3499.13, "sql_generator_ms": 2737.92, "executor_repair_ms": 120.85} (Task: pg_002)
- **[lote_id]** Lote E: 19 (Task: pg_003)
- **[farm_id]** Parousia: 1 (Task: pg_003)
- **[solved_sql]** task_sql::pg_003: question=Qual foi o maior valor diário de receita do leite no Lote E da fazenda Parousia em fevereiro de 2026? || sql=SELECT l.name AS lote,
       m.date_record AS data_registro,
       MAX(m.value) AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote E'
  AND k.name_kpi = 'Receita do Leite'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name, m.date_record
ORDER BY valor DESC
LIMIT 1; (Task: pg_003)
- **[stage_metrics]** task_metrics::pg_003: {"planner_ms": 4073.09, "sql_generator_ms": 3208.76, "executor_repair_ms": 126.22} (Task: pg_003)
- **[farm_id]** Parousia: 1 (Task: pg_004)
- **[lote_id]** Lote B: 18 (Task: pg_004)
- **[solved_sql]** task_sql::pg_004: question=Liste os dias em que o preço do leite ficou acima de 2,0 no Lote B da fazenda Parousia em janeiro de 2026. || sql=SELECT m.date_record AS data_registro,
       l.name AS lote,
       SUM(m.value) AS total_feed_cost
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name IN ('Lote B', 'Lote C')
  AND k.name_kpi = 'Total Feed Cost'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
GROUP BY m.date_record, l.name
ORDER BY m.date_record; (Task: pg_004)
- **[stage_metrics]** task_metrics::pg_004: {"planner_ms": 3919.28, "sql_generator_ms": 5445.16, "executor_repair_llm_ms": 3083.53, "executor_repair_attempts": 3.0, "executor_repair_ms": 9557.02} (Task: pg_004)
- **[farm_id]** Parousia: 1 (Task: pg_005)
- **[lote_id]** Lote A: 17 (Task: pg_005)
- **[lote_id]** Lote B: 18 (Task: pg_005)
- **[lote_id]** Lote C: 19 (Task: pg_005)
- **[lote_id]** Lote E: 21 (Task: pg_005)
- **[kpi_id]** Producao: 104 (Task: pg_005)
- **[solved_sql]** task_sql::pg_005: question=Entre os lotes A, B, C e E da fazenda Parousia, qual teve o maior valor de produção em todo fevereiro de 2026? || sql=SELECT l.name AS lote,
       m.date_record AS data_registro,
       SUM(m.value) AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name IN ('Lote A', 'Lote B', 'Lote C', 'Lote E')
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name, m.date_record
ORDER BY valor DESC
LIMIT 1; (Task: pg_005)
- **[stage_metrics]** task_metrics::pg_005: {"planner_ms": 4477.31, "sql_generator_ms": 3369.92, "executor_repair_llm_ms": 3103.72, "executor_repair_attempts": 1.0, "executor_repair_ms": 3276.69} (Task: pg_005)
- **[kpi_id]** Producao: 104 (Task: pg_006)
- **[farm_id]** Parousia: 1 (Task: pg_006)
- **[solved_sql]** task_sql::pg_006: question=Qual é o valor mais recente de produção de cada lote da fazenda Parousia? || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS valor,
  m.date_record AS data
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
ORDER BY l.id, m.date_record DESC; (Task: pg_006)
- **[stage_metrics]** task_metrics::pg_006: {"planner_ms": 3482.61, "sql_generator_ms": 4561.51, "executor_repair_ms": 112.57} (Task: pg_006)
- **[KPI ID]** Consumo: 105 (Task: pg_007)
- **[Farm ID]** Parousia: 1 (Task: pg_007)
- **[Lote ID]** Lote A: 17 (Task: pg_007)
- **[Lote ID]** Lote C: 19 (Task: pg_007)
- **[Lote ID]** Lote E: 21 (Task: pg_007)
- **[solved_sql]** task_sql::pg_007: question=Qual foi o último valor de consumo registrado nos lotes A, C e E da fazenda Parousia? || sql=SELECT DISTINCT ON (l.id) 
       l.name AS lote,
       m.date_record AS data_registro,
       m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Consumo'
  AND l.name IN ('Lote A', 'Lote C', 'Lote E')
ORDER BY l.id, m.date_record DESC; (Task: pg_007)
- **[stage_metrics]** task_metrics::pg_007: {"planner_ms": 4160.74, "sql_generator_ms": 3027.03, "executor_repair_ms": 119.76} (Task: pg_007)
- **[Farm ID]** Parousia: 1 (Task: pg_008)
- **[solved_sql]** task_sql::pg_008: question=No cenário mais recente da fazenda Parousia, quais lotes estão com valor zero para algum indicador? || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS valor,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.farm f ON f.id = m.farm_id
WHERE f.name = 'Parousia'
  AND m.value = 0
ORDER BY l.id, m.date_record DESC; (Task: pg_008)
- **[stage_metrics]** task_metrics::pg_008: {"planner_ms": 3150.98, "sql_generator_ms": 2960.64, "executor_repair_llm_ms": 2348.84, "executor_repair_attempts": 1.0, "executor_repair_ms": 2530.01} (Task: pg_008)
- **[Farm ID]** Parousia: 1 (Task: pg_009)
- **[KPI ID]** preco_leite: 106 (Task: pg_009)
- **[solved_sql]** task_sql::pg_009: question=Entre os lotes da fazenda Parousia, qual possui o maior valor mais recente de preço do leite? || sql=WITH recent_values AS (
    SELECT DISTINCT ON (l.id) m.value AS valor, m.date_record AS data_registro, l.name AS lote
    FROM public.measure m
    JOIN public.farm f ON f.id = m.farm_id
    JOIN public.lote l ON l.id = m.lote_id
    JOIN public.kpi k ON k.id = m.id_kpi_mea
    WHERE f.name = 'Parousia'
      AND k.name_kpi = 'preço do leite'
    ORDER BY l.id, m.date_record DESC
)
SELECT valor, data_registro, lote
FROM recent_values
ORDER BY valor DESC
LIMIT 1; (Task: pg_009)
- **[stage_metrics]** task_metrics::pg_009: {"planner_ms": 3476.84, "sql_generator_ms": 7108.65, "executor_repair_llm_ms": 2891.71, "executor_repair_attempts": 4.0, "executor_repair_ms": 11850.67, "executor_empty_accepted": 1.0} (Task: pg_009)
- **[Lote ID]** Lote A: 17 (Task: pg_010)
- **[Farm ID]** Parousia: 1 (Task: pg_010)
- **[solved_sql]** task_sql::pg_010: question=Mostre o último valor de gordura e proteína do Lote A da fazenda Parousia. || sql=SELECT DISTINCT ON (m.lote_id)
  m.value AS valor,
  m.date_record AS data
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote A'
  AND k.name_kpi IN ('fat', 'pro')
ORDER BY m.lote_id, m.date_record DESC; (Task: pg_010)
- **[stage_metrics]** task_metrics::pg_010: {"planner_ms": 3496.98, "sql_generator_ms": 2815.41, "executor_repair_ms": 110.97} (Task: pg_010)
- **[KPI ID]** Producao: 104 (Task: pg_011)
- **[Farm ID]** Parousia: 1 (Task: pg_011)
- **[solved_sql]** task_sql::pg_011: question=Qual foi o total mensal de produção por lote da fazenda Parousia em janeiro e fevereiro de 2026? || sql=SELECT l.name AS lote,
       DATE_TRUNC('month', m.date_record)::date AS mes,
       SUM(m.value) AS total_producao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'
GROUP BY l.name, mes
ORDER BY mes; (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_011: {"planner_ms": 4571.29, "sql_generator_ms": 5071.7, "executor_repair_ms": 127.35} (Task: pg_011)
- **[KPI ID]** Consumo: 112 (Task: pg_012)
- **[Farm ID]** Parousia: 1 (Task: pg_012)
- **[Lote ID]** Lote B: 18 (Task: pg_012)
- **[solved_sql]** task_sql::pg_012: question=Como ficou a média mensal de consumo do Lote B da fazenda Parousia em janeiro e fevereiro de 2026? || sql=SELECT DATE_TRUNC('month', m.date_record)::date AS mes, AVG(m.value) AS media_consumo
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote B'
  AND k.name_kpi = 'Consumo'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'
GROUP BY mes
ORDER BY mes; (Task: pg_012)
- **[stage_metrics]** task_metrics::pg_012: {"planner_ms": 4687.26, "sql_generator_ms": 4980.55, "executor_repair_ms": 131.99} (Task: pg_012)
- **[Farm ID]** Parousia: 1 (Task: pg_013)
- **[KPI ID]** Feed Cost: 107 (Task: pg_013)
- **[solved_sql]** task_sql::pg_013: question=Em fevereiro de 2026 na fazenda Parousia, qual lote teve a maior média de custo de alimentação? || sql=SELECT * FROM farm WHERE name = 'Parousia'; (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_013: {"planner_ms": 4111.0, "sql_generator_ms": 8538.99, "executor_repair_llm_ms": 2857.07, "executor_repair_attempts": 4.0, "executor_repair_ms": 230.62} (Task: pg_013)
- **[KPI ID]** Animais: 103 (Task: pg_014)
- **[Farm ID]** Parousia: 1 (Task: pg_014)
- **[solved_sql]** task_sql::pg_014: question=Quantos registros mensais entraram no cálculo de animais por lote em janeiro de 2026 na fazenda Parousia? || sql=SELECT l.name AS lote,
       m.date_record AS data_registro,
       COUNT(m.id) AS registros_mensais
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Animais'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
GROUP BY l.name, m.date_record
ORDER BY l.name, m.date_record; (Task: pg_014)
- **[stage_metrics]** task_metrics::pg_014: {"planner_ms": 4114.35, "sql_generator_ms": 5113.44, "executor_repair_ms": 121.87} (Task: pg_014)
- **[Lote ID]** Lote C: 19 (Task: pg_015)
- **[Lote ID]** Lote E: 20 (Task: pg_015)
- **[solved_sql]** task_sql::pg_015: question=Compare o total mensal de consumo médio entre Lote C e Lote E em fevereiro de 2026 na fazenda Parousia. || sql=SELECT l.name AS lote,
       DATE_TRUNC('month', m.date_record)::date AS mes,
       SUM(m.value) AS total_consumo_medio
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'consumo_medio'
  AND l.name IN ('Lote C', 'Lote E')
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name, mes
ORDER BY mes; (Task: pg_015)
- **[stage_metrics]** task_metrics::pg_015: {"planner_ms": 4486.64, "sql_generator_ms": 6431.66, "executor_repair_ms": 109.32} (Task: pg_015)
- **[KPI ID]** Producao: 104 (Task: pg_016)
- **[Farm ID]** Parousia: 1 (Task: pg_016)
- **[solved_sql]** task_sql::pg_016: question=Quais foram os 3 maiores registros de produção em fevereiro de 2026 na fazenda Parousia? || sql=SELECT l.name AS lote,
       m.date_record AS data_registro,
       m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
ORDER BY m.value DESC, m.date_record DESC
LIMIT 3; (Task: pg_016)
- **[stage_metrics]** task_metrics::pg_016: {"planner_ms": 3958.01, "sql_generator_ms": 3076.46, "executor_repair_ms": 115.56} (Task: pg_016)
- **[Farm ID]** Parousia: 1 (Task: pg_017)
- **[KPI ID]** Cow Feed Cost: 107 (Task: pg_017)
- **[solved_sql]** task_sql::pg_017: question=Quem liderou o ranking de custo de alimentação em janeiro de 2026 na fazenda Parousia? || sql=SELECT m.lote_id, SUM(m.value) AS total_custo_alimentacao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Custo de alimentação'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
GROUP BY m.lote_id
ORDER BY total_custo_alimentacao DESC
LIMIT 1; (Task: pg_017)
- **[stage_metrics]** task_metrics::pg_017: {"planner_ms": 3954.91, "sql_generator_ms": 5073.1, "executor_repair_llm_ms": 2783.44, "executor_repair_attempts": 4.0, "executor_repair_ms": 11417.52, "executor_empty_accepted": 1.0} (Task: pg_017)
- **[KPI ID]** DEL: 104 (Task: pg_018)
- **[Farm ID]** Parousia: 1 (Task: pg_018)
- **[solved_sql]** task_sql::pg_018: question=Mostre os 5 maiores valores de DEL em janeiro de 2026 na fazenda Parousia, com lote e dia. || sql=SELECT m.value, m.date_record, l.name AS lote_name
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE k.name_kpi = 'DEL'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
LIMIT 5; (Task: pg_018)
- **[stage_metrics]** task_metrics::pg_018: {"planner_ms": 3799.8, "sql_generator_ms": 4274.98, "executor_repair_llm_ms": 2795.77, "executor_repair_attempts": 4.0, "executor_repair_ms": 116.35} (Task: pg_018)
- **[Lote ID]** Lote C: 19 (Task: pg_019)
- **[Lote ID]** Lote E: 20 (Task: pg_019)
- **[solved_sql]** task_sql::pg_019: question=No mês de fevereiro de 2026, qual lote teve o maior registro de consumo médio na fazenda Parousia? || sql=SELECT l.name AS lote,
       m.date_record AS data_registro,
       AVG(m.value) AS media_consumo
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'consumo_medio'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name, m.date_record
ORDER BY media_consumo DESC
LIMIT 1; (Task: pg_019)
- **[stage_metrics]** task_metrics::pg_019: {"planner_ms": 4085.03, "sql_generator_ms": 3240.48, "executor_repair_ms": 117.35} (Task: pg_019)
- **[KPI ID]** Producao: 104 (Task: pg_020)
- **[Farm ID]** Parousia: 1 (Task: pg_020)
- **[solved_sql]** task_sql::pg_020: question=Para produção em fevereiro de 2026 na fazenda Parousia, mostre os três primeiros colocados do ranking mensal. || sql=SELECT l.name AS lote,
       m.date_record AS data_registro,
       m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
ORDER BY m.value DESC, m.date_record DESC
LIMIT 3; (Task: pg_020)
- **[stage_metrics]** task_metrics::pg_020: {"planner_ms": 4600.74, "sql_generator_ms": 3095.98, "executor_repair_ms": 108.77} (Task: pg_020)
- **[Farm ID]** Parousia: 1 (Task: pg_021)
- **[KPI ID]** Producao: 104 (Task: pg_021)
- **[solved_sql]** task_sql::pg_021: question=Qual foi a média da nota de qualidade da produção por lote na fazenda Parousia em fevereiro de 2026? || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_nota
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_021)
- **[stage_metrics]** task_metrics::pg_021: {"planner_ms": 4312.43, "sql_generator_ms": 2967.0, "executor_repair_ms": 99.34} (Task: pg_021)
- **[farm_id]** Parousia: 1 (Task: pg_022)
- **[kpi_name]** Custo de Alimentação: Feed Cost (Task: pg_022)
- **[solved_sql]** task_sql::pg_022: question=Quantas ocorrências marcadas como recomposição de histórico existem por lote para custo de alimentação na fazenda Parousia? || sql=SELECT l.name AS lote, COUNT(m.id) AS ocorrencias
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'custo de alimentação'
GROUP BY l.name
ORDER BY l.name; (Task: pg_022)
- **[stage_metrics]** task_metrics::pg_022: {"planner_ms": 3578.99, "sql_generator_ms": 5681.28, "executor_repair_llm_ms": 2421.66, "executor_repair_attempts": 4.0, "executor_repair_ms": 10008.35, "executor_empty_accepted": 1.0} (Task: pg_022)
- **[stage_metrics]** task_metrics::pg_023: {"planner_ms": 3135.11, "sql_generator_ms": 6869.35, "executor_repair_llm_ms": 2478.35, "executor_repair_attempts": 2.0, "executor_repair_ms": 5112.04} (Task: pg_023)
- **[KPI ID]** Producao: 104 (Task: pg_024)
- **[KPI ID]** DEL: 105 (Task: pg_024)
- **[farm_id]** Parousia: 1 (Task: pg_024)
- **[lote_id]** Lote A: 17 (Task: pg_024)
- **[solved_sql]** task_sql::pg_024: question=No Lote A da fazenda Parousia, compare a média da nota de qualidade entre produção e DEL. || sql=WITH avg_values AS (
  SELECT k.name_kpi, AVG(m.value) AS avg_value
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.lote l ON l.id = m.lote_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  WHERE f.name = 'Parousia'
    AND l.name = 'Lote A'
  GROUP BY k.name_kpi
)
SELECT 
  (SELECT avg_value FROM avg_values WHERE name_kpi = 'Producao') - 
  (SELECT avg_value FROM avg_values WHERE name_kpi = 'DEL') AS diferenca_producao_del; (Task: pg_024)
- **[stage_metrics]** task_metrics::pg_024: {"planner_ms": 3457.26, "sql_generator_ms": 5221.17, "executor_repair_ms": 119.93} (Task: pg_024)
- **[lote_id]** Lote A: 17 (Task: pg_025)
- **[farm_id]** Parousia: 1 (Task: pg_025)
- **[solved_sql]** task_sql::pg_025: question=Qual é o registro mais recente de consumo médio por lote na fazenda Parousia, trazendo dia, valor e nota de qualidade? || sql=SELECT m.date_record AS dia, m.value AS valor, d.value AS nota_qualidade
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
LEFT JOIN public.dado_complementar d ON d.id = m.id AND d.atributo = 'nota_qualidade'
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'consumo_medio'
ORDER BY l.id, m.date_record DESC; (Task: pg_025)
- **[stage_metrics]** task_metrics::pg_025: {"planner_ms": 3510.0, "sql_generator_ms": 7110.04, "executor_repair_ms": 119.54} (Task: pg_025)
- **[lote_id]** Lote A: 17 (Task: pg_026)
- **[farm_id]** Parousia: 1 (Task: pg_026)
- **[solved_sql]** task_sql::pg_026: question=Quais são os valores mais recentes de cada indicador complementar disponível? || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS valor,
  m.date_record AS data
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
ORDER BY l.id, m.date_record DESC; (Task: pg_026)
- **[stage_metrics]** task_metrics::pg_026: {"planner_ms": 2899.57, "sql_generator_ms": 3501.08, "executor_repair_ms": 123.25} (Task: pg_026)
- **[lote_id]** Lote A: 17 (Task: pg_027)
- **[farm_id]** Parousia: 1 (Task: pg_027)
- **[solved_sql]** task_sql::pg_027: question=Qual indicador complementar teve o maior valor na data mais recente disponível para ele? || sql=WITH latest_dates AS (
    SELECT m.id_kpi_mea, MAX(m.date_record) AS max_date
    FROM measure m
    JOIN kpi k ON k.id = m.id_kpi_mea
    GROUP BY m.id_kpi_mea
)
SELECT k.name_kpi AS indicador_complementar, m.date_record AS data, MAX(m.value) AS valor
FROM measure m
JOIN latest_dates ld ON ld.id_kpi_mea = m.id_kpi_mea AND ld.max_date = m.date_record
JOIN kpi k ON k.id = m.id_kpi_mea
GROUP BY k.name_kpi, m.date_record
ORDER BY valor DESC, data DESC
LIMIT 1; (Task: pg_027)
- **[stage_metrics]** task_metrics::pg_027: {"planner_ms": 3125.38, "sql_generator_ms": 5093.45, "executor_repair_llm_ms": 2813.77, "executor_repair_attempts": 4.0, "executor_repair_ms": 231.65} (Task: pg_027)
- **[lote_id]** Lote A: 17 (Task: pg_028)
- **[lote_id]** Lote B: 18 (Task: pg_028)
- **[lote_id]** Lote C: 19 (Task: pg_028)
- **[solved_sql]** task_sql::pg_028: question=Para cada indicador complementar, mostre a diferença entre o valor mais recente e o valor imediatamente anterior. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.date_record AS data_registro,
  m.value - LAG(m.value) OVER (PARTITION BY l.id ORDER BY m.date_record) AS difference
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
ORDER BY l.id, m.date_record DESC; (Task: pg_028)
- **[stage_metrics]** task_metrics::pg_028: {"planner_ms": 3665.41, "sql_generator_ms": 3675.68, "executor_repair_ms": 104.94} (Task: pg_028)
- **[lote_id]** Lote A: 17 (Task: pg_029)
- **[lote_id]** Lote B: 18 (Task: pg_029)
- **[lote_id]** Lote C: 19 (Task: pg_029)
- **[solved_sql]** task_sql::pg_029: question=Quais indicadores complementares têm valor mais recente acima da média histórica do próprio indicador? || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS feed_efficiency_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Aroeira'
AND k.name_kpi = 'Feed Efficiency'
ORDER BY l.id, m.date_record DESC; (Task: pg_029)
- **[stage_metrics]** task_metrics::pg_029: {"planner_ms": 3837.7, "sql_generator_ms": 6069.65, "executor_repair_llm_ms": 3128.92, "executor_repair_attempts": 2.0, "executor_repair_ms": 5937.02, "executor_empty_accepted": 1.0} (Task: pg_029)
- **[lote_id]** Lote A: 17 (Task: pg_030)
- **[lote_id]** Lote B: 18 (Task: pg_030)
- **[lote_id]** Lote C: 19 (Task: pg_030)
- **[solved_sql]** task_sql::pg_030: question=No histórico complementar, quais foram os três maiores registros já observados, com indicador, data e valor? || sql=SELECT l.name AS lote,
       m.date_record AS data_registro,
       k.name_kpi AS indicador,
       m.value AS valor
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
ORDER BY m.value DESC
LIMIT 3; (Task: pg_030)
- **[stage_metrics]** task_metrics::pg_030: {"planner_ms": 2933.63, "sql_generator_ms": 4104.3, "executor_repair_ms": 134.43} (Task: pg_030)
- **[KPI ID]** Producao: 104 (Task: pg_001)
- **[Farm ID]** Parousia: 1 (Task: pg_001)
- **[Lote ID]** Lote A: 17 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Quais foram os valores de produção do Lote A da fazenda Parousia entre 1 e 7 de janeiro de 2026, mostrando dia e valor? || sql=SELECT m.date_record AS dia, m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote A'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-01-08'; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 3943.8, "sql_generator_ms": 4701.42, "executor_repair_ms": 115.98} (Task: pg_001)
- **[Lote ID]** Lote C: 19 (Task: pg_002)
- **[Farm ID]** Parousia: 1 (Task: pg_002)
- **[solved_sql]** task_sql::pg_002: question=Mostre os registros de consumo do Lote C da fazenda Parousia no mês de fevereiro de 2026, com dia e valor. || sql=SELECT m.date_record AS data,
       m.value AS valor
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE l.name = 'Lote C'
  AND k.name_kpi = 'Consumo'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_002)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 3507.8, "sql_generator_ms": 2769.1, "executor_repair_ms": 108.2} (Task: pg_002)
- **[Lote ID]** Lote E: 19 (Task: pg_003)
- **[Farm ID]** Parousia: 1 (Task: pg_003)
- **[solved_sql]** task_sql::pg_003: question=Qual foi o maior valor diário de receita do leite no Lote E da fazenda Parousia em fevereiro de 2026? || sql=SELECT MAX(m.value) AS maior_valor_diario
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote E'
  AND k.name_kpi = 'Receita do Leite'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_003)
- **[stage_metrics]** task_metrics::pg_003: {"planner_ms": 4256.09, "sql_generator_ms": 3007.98, "executor_repair_ms": 100.77} (Task: pg_003)
- **[KPI ID]** preco_leite: 106 (Task: pg_004)
- **[Farm ID]** Parousia: 1 (Task: pg_004)
- **[Lote ID]** Lote B: 18 (Task: pg_004)
- **[solved_sql]** task_sql::pg_004: question=Liste os dias em que o preço do leite ficou acima de 2,0 no Lote B da fazenda Parousia em janeiro de 2026. || sql=SELECT m.date_record, m.value
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote B'
  AND k.name_kpi = 'Preço do Leite'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
  AND m.value > 2.0
LIMIT 5; (Task: pg_004)
- **[stage_metrics]** task_metrics::pg_004: {"planner_ms": 3891.56, "sql_generator_ms": 8110.33, "executor_repair_llm_ms": 3142.99, "executor_repair_attempts": 4.0, "executor_repair_ms": 12516.24, "executor_empty_accepted": 1.0} (Task: pg_004)
- **[Lote ID]** Lote A: 17 (Task: pg_005)
- **[Lote ID]** Lote B: 18 (Task: pg_005)
- **[Lote ID]** Lote C: 19 (Task: pg_005)
- **[Lote ID]** Lote E: 20 (Task: pg_005)
- **[solved_sql]** task_sql::pg_005: question=Entre os lotes A, B, C e E da fazenda Parousia, qual teve o maior valor de produção em todo fevereiro de 2026? || sql=SELECT m.lote_id, l.name AS lote, SUM(m.value) AS total_producao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
  AND l.name IN ('Lote A', 'Lote B', 'Lote C', 'Lote E')
GROUP BY m.lote_id, l.name
ORDER BY total_producao DESC
LIMIT 1; (Task: pg_005)
- **[stage_metrics]** task_metrics::pg_005: {"planner_ms": 4589.9, "sql_generator_ms": 5608.24, "executor_repair_ms": 120.0} (Task: pg_005)
- **[KPI ID]** Producao: 104 (Task: pg_006)
- **[Farm ID]** Parousia: 1 (Task: pg_006)
- **[solved_sql]** task_sql::pg_006: question=Qual é o valor mais recente de produção de cada lote da fazenda Parousia? || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS valor,
  m.date_record AS data
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
ORDER BY l.id, m.date_record DESC; (Task: pg_006)
- **[stage_metrics]** task_metrics::pg_006: {"planner_ms": 3299.19, "sql_generator_ms": 2737.41, "executor_repair_ms": 105.92} (Task: pg_006)
- **[KPI ID]** Consumo: 105 (Task: pg_007)
- **[Farm ID]** Parousia: 1 (Task: pg_007)
- **[Lote ID]** Lote A: 17 (Task: pg_007)
- **[Lote ID]** Lote C: 19 (Task: pg_007)
- **[Lote ID]** Lote E: 21 (Task: pg_007)
- **[solved_sql]** task_sql::pg_007: question=Qual foi o último valor de consumo registrado nos lotes A, C e E da fazenda Parousia? || sql=WITH ranked_measure AS (
    SELECT l.name AS lote,
           m.date_record AS data_registro,
           m.value AS valor,
           ROW_NUMBER() OVER (PARTITION BY l.id ORDER BY m.date_record DESC) as rn
    FROM public.measure m
    JOIN public.farm f ON f.id = m.farm_id
    JOIN public.kpi k ON k.id = m.id_kpi_mea
    JOIN public.lote l ON l.id = m.lote_id
    WHERE f.name = 'Parousia'
      AND l.name IN ('Lote A', 'Lote C', 'Lote E')
      AND k.name_kpi = 'Consumo'
)
SELECT lote, data_registro, valor
FROM ranked_measure
WHERE rn = 1; (Task: pg_007)
- **[stage_metrics]** task_metrics::pg_007: {"planner_ms": 4048.01, "sql_generator_ms": 5182.05, "executor_repair_ms": 107.36} (Task: pg_007)
- **[Farm ID]** Parousia: 1 (Task: pg_008)
- **[solved_sql]** task_sql::pg_008: question=No cenário mais recente da fazenda Parousia, quais lotes estão com valor zero para algum indicador? || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS valor_zero,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.farm f ON f.id = m.farm_id
WHERE f.name = 'Parousia'
  AND m.value = 0
ORDER BY l.id, m.date_record DESC; (Task: pg_008)
- **[stage_metrics]** task_metrics::pg_008: {"planner_ms": 3168.6, "sql_generator_ms": 2479.3, "executor_repair_llm_ms": 2362.36, "executor_repair_attempts": 1.0, "executor_repair_ms": 2549.1} (Task: pg_008)
- **[Farm ID]** Parousia: 1 (Task: pg_009)
- **[solved_sql]** task_sql::pg_009: question=Entre os lotes da fazenda Parousia, qual possui o maior valor mais recente de preço do leite? || sql=SELECT l.name AS lote,
       m.date_record AS data_registro,
       m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'preço do leite'
ORDER BY m.value DESC, m.date_record DESC
LIMIT 1; (Task: pg_009)
- **[stage_metrics]** task_metrics::pg_009: {"planner_ms": 3532.14, "sql_generator_ms": 2811.67, "executor_repair_llm_ms": 2448.2, "executor_repair_attempts": 4.0, "executor_repair_ms": 10521.03, "executor_empty_accepted": 1.0} (Task: pg_009)
- **[Lote ID]** Lote A: 17 (Task: pg_010)
- **[Farm ID]** Parousia: 1 (Task: pg_010)
- **[solved_sql]** task_sql::pg_010: question=Mostre o último valor de gordura e proteína do Lote A da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS valor,
  m.date_record AS data
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote A'
  AND k.name_kpi IN ('fat', 'pro')
ORDER BY l.id, m.date_record DESC; (Task: pg_010)
- **[stage_metrics]** task_metrics::pg_010: {"planner_ms": 3792.32, "sql_generator_ms": 2837.03, "executor_repair_ms": 111.23} (Task: pg_010)
- **[KPI ID]** Producao: 104 (Task: pg_011)
- **[Farm ID]** Parousia: 1 (Task: pg_011)
- **[solved_sql]** task_sql::pg_011: question=Qual foi o total mensal de produção por lote da fazenda Parousia em janeiro e fevereiro de 2026? || sql=SELECT l.name AS lote,
       DATE_TRUNC('month', m.date_record)::date AS mes,
       SUM(m.value) AS total_producao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'
GROUP BY l.name, mes
ORDER BY mes; (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_011: {"planner_ms": 4376.51, "sql_generator_ms": 3154.62, "executor_repair_ms": 120.67} (Task: pg_011)
- **[Lote ID]** Lote B: 18 (Task: pg_012)
- **[Farm ID]** Parousia: 1 (Task: pg_012)
- **[solved_sql]** task_sql::pg_012: question=Como ficou a média mensal de consumo do Lote B da fazenda Parousia em janeiro e fevereiro de 2026? || sql=SELECT DATE_TRUNC('month', m.date_record)::date AS mes,
       AVG(m.value) AS media_consumo
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote B'
  AND k.name_kpi = 'Consumo'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'
GROUP BY mes
ORDER BY mes; (Task: pg_012)
- **[stage_metrics]** task_metrics::pg_012: {"planner_ms": 4468.07, "sql_generator_ms": 3106.68, "executor_repair_ms": 128.31} (Task: pg_012)
- **[Farm ID]** Parousia: 1 (Task: pg_013)
- **[KPI ID]** Feed Cost: 107 (Task: pg_013)
- **[solved_sql]** task_sql::pg_013: question=Em fevereiro de 2026 na fazenda Parousia, qual lote teve a maior média de custo de alimentação? || sql=SELECT m.date_record, f.name AS farm_name, k.name_kpi, l.name AS lote_name, m.value
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Custo de Alimentação'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
LIMIT 5; (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_013: {"planner_ms": 4272.6, "sql_generator_ms": 9846.92, "executor_repair_llm_ms": 2899.14, "executor_repair_attempts": 4.0, "executor_repair_ms": 11896.06, "executor_empty_accepted": 1.0} (Task: pg_013)
- **[KPI ID]** Animais: 103 (Task: pg_014)
- **[Farm ID]** Parousia: 1 (Task: pg_014)
- **[solved_sql]** task_sql::pg_014: question=Quantos registros mensais entraram no cálculo de animais por lote em janeiro de 2026 na fazenda Parousia? || sql=SELECT l.name AS lote,
       m.date_record AS data_registro,
       m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Animais'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
ORDER BY l.name, m.date_record; (Task: pg_014)
- **[stage_metrics]** task_metrics::pg_014: {"planner_ms": 4252.98, "sql_generator_ms": 4938.05, "executor_repair_ms": 115.81} (Task: pg_014)
- **[Lote ID]** Lote C: 19 (Task: pg_015)
- **[Lote ID]** Lote E: 20 (Task: pg_015)
- **[solved_sql]** task_sql::pg_015: question=Compare o total mensal de consumo médio entre Lote C e Lote E em fevereiro de 2026 na fazenda Parousia. || sql=SELECT l.name AS lote,
       DATE_TRUNC('month', m.date_record)::date AS mes,
       SUM(m.value) AS total_consumo_medio
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'consumo_medio'
  AND l.name IN ('Lote C', 'Lote E')
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name, mes
ORDER BY mes; (Task: pg_015)
- **[stage_metrics]** task_metrics::pg_015: {"planner_ms": 4431.4, "sql_generator_ms": 3307.28, "executor_repair_ms": 113.63} (Task: pg_015)
- **[KPI ID]** Producao: 104 (Task: pg_016)
- **[Farm ID]** Parousia: 1 (Task: pg_016)
- **[solved_sql]** task_sql::pg_016: question=Quais foram os 3 maiores registros de produção em fevereiro de 2026 na fazenda Parousia? || sql=SELECT l.name AS lote,
       m.date_record AS data_registro,
       m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
ORDER BY m.value DESC, m.date_record DESC
LIMIT 3; (Task: pg_016)
- **[stage_metrics]** task_metrics::pg_016: {"planner_ms": 4032.99, "sql_generator_ms": 3030.27, "executor_repair_ms": 113.47} (Task: pg_016)
- **[KPI ID]** Custo de Alimentação: 107 (Task: pg_017)
- **[Farm ID]** Parousia: 1 (Task: pg_017)
- **[solved_sql]** task_sql::pg_017: question=Quem liderou o ranking de custo de alimentação em janeiro de 2026 na fazenda Parousia? || sql=SELECT name FROM public.farm WHERE name = 'Parousia'; (Task: pg_017)
- **[stage_metrics]** task_metrics::pg_017: {"planner_ms": 4144.88, "sql_generator_ms": 9180.23, "executor_repair_llm_ms": 3149.47, "executor_repair_attempts": 4.0, "executor_repair_ms": 226.97} (Task: pg_017)
- **[KPI ID]** DEL: 104 (Task: pg_018)
- **[Farm ID]** Parousia: 1 (Task: pg_018)
- **[solved_sql]** task_sql::pg_018: question=Mostre os 5 maiores valores de DEL em janeiro de 2026 na fazenda Parousia, com lote e dia. || sql=SELECT l.name AS lote,
       m.date_record AS data,
       m.value AS valor
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'DEL'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
ORDER BY m.value DESC
LIMIT 5; (Task: pg_018)
- **[stage_metrics]** task_metrics::pg_018: {"planner_ms": 3655.53, "sql_generator_ms": 3350.3, "executor_repair_ms": 117.58} (Task: pg_018)
- **[Lote ID]** Lote C: 19 (Task: pg_019)
- **[Lote ID]** Lote E: 20 (Task: pg_019)
- **[solved_sql]** task_sql::pg_019: question=No mês de fevereiro de 2026, qual lote teve o maior registro de consumo médio na fazenda Parousia? || sql=SELECT l.name AS lote,
       m.date_record AS data_registro,
       AVG(m.value) AS media_consumo
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'consumo_medio'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name, m.date_record
ORDER BY media_consumo DESC
LIMIT 1; (Task: pg_019)
- **[stage_metrics]** task_metrics::pg_019: {"planner_ms": 3889.47, "sql_generator_ms": 3064.57, "executor_repair_llm_ms": 2844.31, "executor_repair_attempts": 1.0, "executor_repair_ms": 3035.43} (Task: pg_019)
- **[KPI ID]** Producao: 104 (Task: pg_020)
- **[Farm ID]** Parousia: 1 (Task: pg_020)
- **[solved_sql]** task_sql::pg_020: question=Para produção em fevereiro de 2026 na fazenda Parousia, mostre os três primeiros colocados do ranking mensal. || sql=SELECT l.name AS lote,
       m.date_record AS data_registro,
       m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
ORDER BY m.value DESC, m.date_record DESC
LIMIT 3; (Task: pg_020)
- **[stage_metrics]** task_metrics::pg_020: {"planner_ms": 4396.79, "sql_generator_ms": 3029.0, "executor_repair_ms": 121.78} (Task: pg_020)
- **[Farm ID]** Parousia: 1 (Task: pg_021)
- **[KPI ID]** Producao: 104 (Task: pg_021)
- **[solved_sql]** task_sql::pg_021: question=Qual foi a média da nota de qualidade da produção por lote na fazenda Parousia em fevereiro de 2026? || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_nota
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_021)
- **[stage_metrics]** task_metrics::pg_021: {"planner_ms": 4130.64, "sql_generator_ms": 2847.68, "executor_repair_ms": 99.81} (Task: pg_021)
- **[farm_id]** Parousia: 1 (Task: pg_022)
- **[kpi_id]** custo de alimentação: 106 (Task: pg_022)
- **[solved_sql]** task_sql::pg_022: question=Quantas ocorrências marcadas como recomposição de histórico existem por lote para custo de alimentação na fazenda Parousia? || sql=SELECT l.name AS lote, COUNT(m.id) AS ocorrencias
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi LIKE '%custo de alimentação%'
GROUP BY l.name
ORDER BY l.name; (Task: pg_022)
- **[stage_metrics]** task_metrics::pg_022: {"planner_ms": 3753.13, "sql_generator_ms": 5588.15, "executor_repair_llm_ms": 2451.02, "executor_repair_attempts": 4.0, "executor_repair_ms": 10026.08, "executor_empty_accepted": 1.0} (Task: pg_022)
- **[stage_metrics]** task_metrics::pg_023: {"planner_ms": 3135.58, "sql_generator_ms": 4126.54, "executor_repair_llm_ms": 2604.11, "executor_repair_attempts": 2.0, "executor_repair_ms": 5137.69} (Task: pg_023)
- **[lote_id]** Lote A: 17 (Task: pg_024)
- **[farm_id]** Parousia: 1 (Task: pg_024)
- **[solved_sql]** task_sql::pg_024: question=No Lote A da fazenda Parousia, compare a média da nota de qualidade entre produção e DEL. || sql=SELECT l.name AS lote, f.name AS fazenda, k.name_kpi, AVG(m.value) AS media_nota_qualidade
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote A'
  AND k.name_kpi IN ('Producao', 'DEL')
GROUP BY l.name, f.name, k.name_kpi; (Task: pg_024)
- **[stage_metrics]** task_metrics::pg_024: {"planner_ms": 3641.53, "sql_generator_ms": 4393.82, "executor_repair_ms": 113.42} (Task: pg_024)
- **[farm_id]** Parousia: 1 (Task: pg_025)
- **[lote_id]** Lote A: 17 (Task: pg_025)
- **[solved_sql]** task_sql::pg_025: question=Qual é o registro mais recente de consumo médio por lote na fazenda Parousia, trazendo dia, valor e nota de qualidade? || sql=SELECT m.date_record AS dia, m.value AS valor, d.value AS nota_qualidade
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
LEFT JOIN public.dado_complementar d ON d.id = m.id AND d.atributo = 'nota_qualidade'
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'consumo_medio'
ORDER BY m.date_record DESC; (Task: pg_025)
- **[stage_metrics]** task_metrics::pg_025: {"planner_ms": 3283.16, "sql_generator_ms": 6071.05, "executor_repair_ms": 109.31} (Task: pg_025)
- **[lote_id]** Lote A: 17 (Task: pg_026)
- **[farm_id]** Parousia: 1 (Task: pg_026)
- **[solved_sql]** task_sql::pg_026: question=Quais são os valores mais recentes de cada indicador complementar disponível? || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS valor,
  m.date_record AS data
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
ORDER BY l.id, m.date_record DESC; (Task: pg_026)
- **[stage_metrics]** task_metrics::pg_026: {"planner_ms": 3586.1, "sql_generator_ms": 3439.78, "executor_repair_ms": 104.68} (Task: pg_026)
- **[lote_id]** Lote A: 17 (Task: pg_027)
- **[farm_id]** Parousia: 1 (Task: pg_027)
- **[solved_sql]** task_sql::pg_027: question=Qual indicador complementar teve o maior valor na data mais recente disponível para ele? || sql=SELECT d.value, d.data_ref, k.name_kpi
FROM dado_complementar d
JOIN measure m ON d.id = m.id_kpi_mea
JOIN kpi k ON m.id_kpi_mea = k.id
ORDER BY d.data_ref DESC, d.value DESC
LIMIT 1; (Task: pg_027)
- **[stage_metrics]** task_metrics::pg_027: {"planner_ms": 3381.35, "sql_generator_ms": 2743.84, "executor_repair_ms": 115.62} (Task: pg_027)
- **[lote_id]** Lote A: 17 (Task: pg_028)
- **[lote_id]** Lote B: 18 (Task: pg_028)
- **[lote_id]** Lote C: 19 (Task: pg_028)
- **[solved_sql]** task_sql::pg_028: question=Para cada indicador complementar, mostre a diferença entre o valor mais recente e o valor imediatamente anterior. || sql=WITH RankedMeasures AS (
  SELECT m.id_kpi_mea, m.lote_id, m.date_record, m.value,
         ROW_NUMBER() OVER (PARTITION BY m.id_kpi_mea, m.lote_id ORDER BY m.date_record DESC) AS rn
  FROM public.measure m
)
SELECT l.name AS lote, rm1.date_record AS data_registro, rm1.value - rm2.value AS difference
FROM RankedMeasures rm1
JOIN RankedMeasures rm2 ON rm1.id_kpi_mea = rm2.id_kpi_mea AND rm1.lote_id = rm2.lote_id AND rm1.rn = 1 AND rm2.rn = 2
JOIN public.lote l ON l.id = rm1.lote_id
ORDER BY l.name, rm1.date_record DESC; (Task: pg_028)
- **[stage_metrics]** task_metrics::pg_028: {"planner_ms": 3809.26, "sql_generator_ms": 6597.74, "executor_repair_ms": 121.91} (Task: pg_028)
- **[lote_id]** Lote A: 17 (Task: pg_029)
- **[lote_id]** Lote B: 18 (Task: pg_029)
- **[lote_id]** Lote C: 19 (Task: pg_029)
- **[solved_sql]** task_sql::pg_029: question=Quais indicadores complementares têm valor mais recente acima da média histórica do próprio indicador? || sql=WITH RankedMeasures AS (
    SELECT 
        m.id_kpi_mea,
        m.lote_id,
        m.farm_id,
        m.date_record,
        m.value,
        ROW_NUMBER() OVER (PARTITION BY m.id_kpi_mea, m.lote_id ORDER BY m.date_record DESC) as rn
    FROM public.measure m
    JOIN public.kpi k ON k.id = m.id_kpi_mea
    JOIN public.farm f ON f.id = m.farm_id
    WHERE f.name = 'Aroeira'
    AND k.name_kpi = 'Feed Efficiency'
)
SELECT 
    l.name AS lote,
    rm.value AS feed_efficiency_mais_recente,
    rm.date_record AS data_registro
FROM RankedMeasures rm
JOIN public.lote l ON l.id = rm.lote_id
WHERE rm.rn = 1
ORDER BY l.id, rm.date_record DESC; (Task: pg_029)
- **[stage_metrics]** task_metrics::pg_029: {"planner_ms": 3900.93, "sql_generator_ms": 5201.14, "executor_repair_llm_ms": 3211.18, "executor_repair_attempts": 2.0, "executor_repair_ms": 6538.85, "executor_empty_accepted": 1.0} (Task: pg_029)
- **[lote_id]** Lote A: 17 (Task: pg_030)
- **[farm_id]** Aroeira: 1 (Task: pg_030)
- **[solved_sql]** task_sql::pg_030: question=No histórico complementar, quais foram os três maiores registros já observados, com indicador, data e valor? || sql=SELECT l.name AS lote,
       m.date_record AS data,
       m.value AS valor
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi IN ('fat', 'pro', 'preco_leite')
ORDER BY m.value DESC, m.date_record DESC
LIMIT 3; (Task: pg_030)
- **[stage_metrics]** task_metrics::pg_030: {"planner_ms": 2898.63, "sql_generator_ms": 2589.55, "executor_repair_ms": 118.0} (Task: pg_030)
- **[kpi_id]** Producao: 104 (Task: pg_001)
- **[farm_id]** Parousia: 1 (Task: pg_001)
- **[lote_id]** Lote A: 17 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Quais foram os valores de produção do Lote A da fazenda Parousia entre 1 e 7 de janeiro de 2026, mostrando dia e valor? || sql=SELECT m.date_record AS dia, m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote A'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-01-08'
LIMIT 5; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 4146.36, "sql_generator_ms": 4680.03, "executor_repair_ms": 121.44} (Task: pg_001)
- **[lote_id]** Lote C: 19 (Task: pg_002)
- **[farm_id]** Parousia: 1 (Task: pg_002)
- **[solved_sql]** task_sql::pg_002: question=Mostre os registros de consumo do Lote C da fazenda Parousia no mês de fevereiro de 2026, com dia e valor. || sql=SELECT l.name AS lote, m.date_record AS data, m.value AS valor
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE l.name = 'Lote C'
  AND k.name_kpi = 'Consumo'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_002)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 3529.08, "sql_generator_ms": 3195.43, "executor_repair_ms": 109.83} (Task: pg_002)
- **[farm_id]** Parousia: 1 (Task: pg_003)
- **[lote_id]** Lote E: 20 (Task: pg_003)
- **[solved_sql]** task_sql::pg_003: question=Qual foi o maior valor diário de receita do leite no Lote E da fazenda Parousia em fevereiro de 2026? || sql=SELECT MAX(m.value) AS maior_valor_diario
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote E'
  AND k.name_kpi = 'Receita do Leite'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_003)
- **[stage_metrics]** task_metrics::pg_003: {"planner_ms": 4112.9, "sql_generator_ms": 2949.17, "executor_repair_ms": 122.11} (Task: pg_003)
- **[lote_id]** Lote A: 17 (Task: pg_001)
- **[farm_id]** Parousia: 1 (Task: pg_001)
- **[kpi_id]** Producao: 104 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Quais foram os valores de produção do Lote A da fazenda Parousia entre 1 e 7 de janeiro de 2026, mostrando dia e valor? || sql=SELECT m.date_record AS dia, m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote A'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-01-08'
ORDER BY m.date_record; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 3973.02, "sql_generator_ms": 4823.16, "executor_repair_ms": 106.5} (Task: pg_001)
- **[farm_id]** Parousia: 1 (Task: pg_002)
- **[lote_id]** Lote C: 19 (Task: pg_002)
- **[solved_sql]** task_sql::pg_002: question=Mostre os registros de consumo do Lote C da fazenda Parousia no mês de fevereiro de 2026, com dia e valor. || sql=SELECT * FROM measure m
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE l.name = 'Lote C'
  AND k.name_kpi = 'Consumo'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
LIMIT 5; (Task: pg_002)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 3432.05, "sql_generator_ms": 4526.47, "executor_repair_ms": 122.81} (Task: pg_002)
- **[lote_id]** Lote E: 20 (Task: pg_003)
- **[farm_id]** Parousia: 1 (Task: pg_003)
- **[solved_sql]** task_sql::pg_003: question=Qual foi o maior valor diário de receita do leite no Lote E da fazenda Parousia em fevereiro de 2026? || sql=SELECT m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote E'
  AND k.name_kpi = 'Receita do Leite'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
ORDER BY m.value DESC
LIMIT 1; (Task: pg_003)
- **[stage_metrics]** task_metrics::pg_003: {"planner_ms": 4275.86, "sql_generator_ms": 4955.49, "executor_repair_ms": 127.3} (Task: pg_003)
- **[farm_id]** Parousia: 1 (Task: pg_004)
- **[lote_id]** Lote B: 18 (Task: pg_004)
- **[solved_sql]** task_sql::pg_004: question=Liste os dias em que o preço do leite ficou acima de 2,0 no Lote B da fazenda Parousia em janeiro de 2026. || sql=SELECT m.date_record AS data_registro,
       l.name AS lote,
       SUM(m.value) AS total_feed_cost
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name IN ('Lote B', 'Lote C')
  AND k.name_kpi = 'Total Feed Cost'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
GROUP BY m.date_record, l.name
ORDER BY m.date_record; (Task: pg_004)
- **[stage_metrics]** task_metrics::pg_004: {"planner_ms": 4161.97, "sql_generator_ms": 5090.95, "executor_repair_llm_ms": 2956.75, "executor_repair_attempts": 1.0, "executor_repair_ms": 3178.4} (Task: pg_004)
- **[farm_id]** Parousia: 1 (Task: pg_005)
- **[lote_id]** Lote A: 17 (Task: pg_005)
- **[lote_id]** Lote B: 18 (Task: pg_005)
- **[lote_id]** Lote C: 19 (Task: pg_005)
- **[lote_id]** Lote E: 20 (Task: pg_005)
- **[solved_sql]** task_sql::pg_005: question=Entre os lotes A, B, C e E da fazenda Parousia, qual teve o maior valor de produção em todo fevereiro de 2026? || sql=SELECT m.lote_id, SUM(m.value) AS total_producao
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN farm f ON f.id = m.farm_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
  AND m.lote_id IN (17, 18, 19, 20)
GROUP BY m.lote_id
ORDER BY total_producao DESC
LIMIT 1; (Task: pg_005)
- **[stage_metrics]** task_metrics::pg_005: {"planner_ms": 4560.52, "sql_generator_ms": 8250.32, "executor_repair_ms": 105.07} (Task: pg_005)
- **[kpi_id]** Producao: 104 (Task: pg_006)
- **[farm_id]** Parousia: 1 (Task: pg_006)
- **[solved_sql]** task_sql::pg_006: question=Qual é o valor mais recente de produção de cada lote da fazenda Parousia? || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS valor,
  m.date_record AS data
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
ORDER BY l.id, m.date_record DESC; (Task: pg_006)
- **[stage_metrics]** task_metrics::pg_006: {"planner_ms": 3416.1, "sql_generator_ms": 4488.3, "executor_repair_ms": 98.61} (Task: pg_006)
- **[kpi_id]** Consumo: 105 (Task: pg_007)
- **[farm_id]** Parousia: 1 (Task: pg_007)
- **[lote_id]** Lote A: 17 (Task: pg_007)
- **[lote_id]** Lote C: 19 (Task: pg_007)
- **[lote_id]** Lote E: 20 (Task: pg_007)
- **[solved_sql]** task_sql::pg_007: question=Qual foi o último valor de consumo registrado nos lotes A, C e E da fazenda Parousia? || sql=SELECT m.lote_id, m.date_record, m.value
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN farm f ON f.id = m.farm_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Consumo'
  AND m.lote_id IN (17, 19, 21) -- Assuming Lote A is ID 17, Lote C is ID 19, and Lote E is ID 21
ORDER BY m.lote_id, m.date_record DESC
LIMIT 3; (Task: pg_007)
- **[stage_metrics]** task_metrics::pg_007: {"planner_ms": 4074.03, "sql_generator_ms": 4444.2, "executor_repair_ms": 122.03} (Task: pg_007)
- **[farm_id]** Parousia: 1 (Task: pg_008)
- **[solved_sql]** task_sql::pg_008: question=No cenário mais recente da fazenda Parousia, quais lotes estão com valor zero para algum indicador? || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS valor,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND m.value = 0
ORDER BY l.id, m.date_record DESC; (Task: pg_008)
- **[stage_metrics]** task_metrics::pg_008: {"planner_ms": 3491.53, "sql_generator_ms": 2540.04, "executor_repair_llm_ms": 2344.54, "executor_repair_attempts": 1.0, "executor_repair_ms": 2512.27} (Task: pg_008)
- **[stage_metrics]** task_metrics::pg_009: {"planner_ms": 3675.21, "sql_generator_ms": 4845.91, "executor_repair_llm_ms": 2946.32, "executor_repair_attempts": 2.0, "executor_repair_ms": 6067.35} (Task: pg_009)
- **[lote_id]** Lote A: 17 (Task: pg_010)
- **[farm_id]** Parousia: 1 (Task: pg_010)
- **[solved_sql]** task_sql::pg_010: question=Mostre o último valor de gordura e proteína do Lote A da fazenda Parousia. || sql=SELECT DISTINCT ON (k.name_kpi)
  m.date_record AS data,
  m.value AS valor,
  k.name_kpi AS metric
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote A'
  AND k.name_kpi IN ('fat', 'pro')
ORDER BY k.name_kpi, m.date_record DESC; (Task: pg_010)
- **[stage_metrics]** task_metrics::pg_010: {"planner_ms": 4114.22, "sql_generator_ms": 3600.32, "executor_repair_ms": 119.3} (Task: pg_010)
- **[kpi_id]** Producao: 104 (Task: pg_011)
- **[farm_id]** Parousia: 1 (Task: pg_011)
- **[solved_sql]** task_sql::pg_011: question=Qual foi o total mensal de produção por lote da fazenda Parousia em janeiro e fevereiro de 2026? || sql=SELECT 
  l.name AS lote,
  DATE_TRUNC('month', m.date_record)::date AS mes,
  SUM(m.value) AS total_producao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'
GROUP BY l.name, mes
ORDER BY mes; (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_011: {"planner_ms": 4514.49, "sql_generator_ms": 3208.13, "executor_repair_ms": 116.57} (Task: pg_011)
- **[lote_id]** Lote B: 18 (Task: pg_012)
- **[farm_id]** Parousia: 1 (Task: pg_012)
- **[solved_sql]** task_sql::pg_012: question=Como ficou a média mensal de consumo do Lote B da fazenda Parousia em janeiro e fevereiro de 2026? || sql=SELECT DATE_TRUNC('month', m.date_record)::date AS mes, AVG(m.value) AS media_consumo
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote B'
  AND k.name_kpi = 'Consumo'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'
GROUP BY mes
ORDER BY mes; (Task: pg_012)
- **[stage_metrics]** task_metrics::pg_012: {"planner_ms": 4557.92, "sql_generator_ms": 5029.74, "executor_repair_ms": 115.84} (Task: pg_012)
- **[farm_id]** Parousia: 1 (Task: pg_013)
- **[lote_id]** Lote A: 17 (Task: pg_013)
- **[lote_id]** Lote B: 18 (Task: pg_013)
- **[lote_id]** Lote C: 19 (Task: pg_013)
- **[solved_sql]** task_sql::pg_013: question=Em fevereiro de 2026 na fazenda Parousia, qual lote teve a maior média de custo de alimentação? || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_custo_alimentacao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Cost'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY media_custo_alimentacao DESC
LIMIT 1; (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_013: {"planner_ms": 4051.51, "sql_generator_ms": 3166.69, "executor_repair_ms": 116.65} (Task: pg_013)
- **[KPI ID]** Animais: 103 (Task: pg_014)
- **[Farm ID]** Parousia: 1 (Task: pg_014)
- **[solved_sql]** task_sql::pg_014: question=Quantos registros mensais entraram no cálculo de animais por lote em janeiro de 2026 na fazenda Parousia? || sql=SELECT COUNT(*) AS total_registros
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Animais'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'; (Task: pg_014)
- **[stage_metrics]** task_metrics::pg_014: {"planner_ms": 4291.2, "sql_generator_ms": 4592.24, "executor_repair_ms": 117.66} (Task: pg_014)
- **[lote_id]** Lote C: 19 (Task: pg_015)
- **[lote_id]** Lote E: 20 (Task: pg_015)
- **[solved_sql]** task_sql::pg_015: question=Compare o total mensal de consumo médio entre Lote C e Lote E em fevereiro de 2026 na fazenda Parousia. || sql=SELECT l.name AS lote,
       DATE_TRUNC('month', m.date_record)::date AS mes,
       SUM(m.value) AS total_consumo_mensal
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'consumo_medio'
  AND l.name IN ('Lote C', 'Lote E')
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name, mes
ORDER BY mes; (Task: pg_015)
- **[stage_metrics]** task_metrics::pg_015: {"planner_ms": 4552.86, "sql_generator_ms": 3258.29, "executor_repair_ms": 121.69} (Task: pg_015)
- **[KPI ID]** Producao: 104 (Task: pg_016)
- **[Farm ID]** Parousia: 1 (Task: pg_016)
- **[solved_sql]** task_sql::pg_016: question=Quais foram os 3 maiores registros de produção em fevereiro de 2026 na fazenda Parousia? || sql=SELECT 
    l.name AS lote,
    m.date_record AS data_registro,
    m.value AS valor
FROM 
    public.measure m
JOIN 
    public.farm f ON f.id = m.farm_id
JOIN 
    public.lote l ON l.id = m.lote_id
JOIN 
    public.kpi k ON k.id = m.id_kpi_mea
WHERE 
    f.name = 'Parousia'
    AND k.name_kpi = 'Producao'
    AND m.date_record >= DATE '2026-02-01'
    AND m.date_record < DATE '2026-03-01'
ORDER BY 
    m.value DESC, 
    m.date_record DESC
LIMIT 3; (Task: pg_016)
- **[stage_metrics]** task_metrics::pg_016: {"planner_ms": 4049.43, "sql_generator_ms": 3095.54, "executor_repair_ms": 117.09} (Task: pg_016)
- **[KPI ID]** Feed Cost: 106 (Task: pg_017)
- **[Farm ID]** Parousia: 1 (Task: pg_017)
- **[solved_sql]** task_sql::pg_017: question=Quem liderou o ranking de custo de alimentação em janeiro de 2026 na fazenda Parousia? || sql=SELECT m.value, f.name AS farm_name, k.name_kpi, l.name AS lote_name, m.date_record
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Cost'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
LIMIT 5; (Task: pg_017)
- **[stage_metrics]** task_metrics::pg_017: {"planner_ms": 4080.67, "sql_generator_ms": 5311.87, "executor_repair_ms": 122.1} (Task: pg_017)
- **[Farm ID]** Parousia: 1 (Task: pg_018)
- **[KPI ID]** DEL: 104 (Task: pg_018)
- **[solved_sql]** task_sql::pg_018: question=Mostre os 5 maiores valores de DEL em janeiro de 2026 na fazenda Parousia, com lote e dia. || sql=SELECT m.value, m.date_record, l.name AS lote_name
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE k.name_kpi = 'DEL'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
ORDER BY m.value DESC
LIMIT 5; (Task: pg_018)
- **[stage_metrics]** task_metrics::pg_018: {"planner_ms": 3685.57, "sql_generator_ms": 4495.07, "executor_repair_ms": 115.68} (Task: pg_018)
- **[lote_id]** Lote A: 17 (Task: pg_019)
- **[farm_id]** Parousia: 1 (Task: pg_019)
- **[solved_sql]** task_sql::pg_019: question=No mês de fevereiro de 2026, qual lote teve o maior registro de consumo médio na fazenda Parousia? || sql=SELECT m.lote_id, AVG(m.value) AS media_consumo
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'consumo_medio'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY m.lote_id
ORDER BY media_consumo DESC
LIMIT 1; (Task: pg_019)
- **[stage_metrics]** task_metrics::pg_019: {"planner_ms": 4120.67, "sql_generator_ms": 6899.98, "executor_repair_ms": 115.98} (Task: pg_019)
- **[KPI ID]** Producao: 104 (Task: pg_020)
- **[farm_id]** Parousia: 1 (Task: pg_020)
- **[solved_sql]** task_sql::pg_020: question=Para produção em fevereiro de 2026 na fazenda Parousia, mostre os três primeiros colocados do ranking mensal. || sql=SELECT l.name AS lote,
       DATE_TRUNC('month', m.date_record)::date AS mes,
       SUM(m.value) AS total_producao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name, mes
ORDER BY total_producao DESC
LIMIT 3; (Task: pg_020)
- **[stage_metrics]** task_metrics::pg_020: {"planner_ms": 4267.55, "sql_generator_ms": 4005.61, "executor_repair_llm_ms": 2950.68, "executor_repair_attempts": 2.0, "executor_repair_ms": 113.52} (Task: pg_020)
- **[farm_id]** Parousia: 1 (Task: pg_021)
- **[KPI ID]** Producao: 104 (Task: pg_021)
- **[solved_sql]** task_sql::pg_021: question=Qual foi a média da nota de qualidade da produção por lote na fazenda Parousia em fevereiro de 2026? || sql=SELECT
  l.name AS lote,
  AVG(m.value) AS media_nota_qualidade
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_021)
- **[stage_metrics]** task_metrics::pg_021: {"planner_ms": 4109.16, "sql_generator_ms": 4378.16, "executor_repair_ms": 111.97} (Task: pg_021)
- **[stage_metrics]** task_metrics::pg_022: {"planner_ms": 3498.79, "sql_generator_ms": 5351.02, "executor_repair_ms": 6968.94, "executor_repair_llm_ms": 3412.05, "executor_repair_attempts": 2.0} (Task: pg_022)
- **[KPI ID]** Consumo: 105 (Task: pg_023)
- **[Farm ID]** Parousia: 1 (Task: pg_023)
- **[solved_sql]** task_sql::pg_023: question=Mostre os 10 registros mais recentes de consumo com menor nota de qualidade na fazenda Parousia. || sql=SELECT
  l.name AS lote,
  m.date_record AS data,
  m.value AS valor
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'Consumo'
ORDER BY m.date_record DESC, m.value ASC
LIMIT 10; (Task: pg_023)
- **[stage_metrics]** task_metrics::pg_023: {"planner_ms": 3346.53, "sql_generator_ms": 4179.46, "executor_repair_llm_ms": 2666.39, "executor_repair_attempts": 2.0, "executor_repair_ms": 114.18} (Task: pg_023)
- **[Farm ID]** Parousia: 1 (Task: pg_024)
- **[Lote ID]** Lote A: 17 (Task: pg_024)
- **[solved_sql]** task_sql::pg_024: question=No Lote A da fazenda Parousia, compare a média da nota de qualidade entre produção e DEL. || sql=SELECT
  l.name AS lote,
  k.name_kpi AS kpi,
  AVG(m.value) AS media_nota_qualidade
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote A'
  AND k.name_kpi IN ('Producao', 'DEL')
GROUP BY l.name, k.name_kpi
ORDER BY l.name, k.name_kpi; (Task: pg_024)
- **[stage_metrics]** task_metrics::pg_024: {"planner_ms": 4021.02, "sql_generator_ms": 8161.56, "executor_repair_ms": 123.62} (Task: pg_024)
- **[Farm ID]** Parousia: 1 (Task: pg_025)
- **[KPI ID]** Consumo: 105 (Task: pg_025)
- **[solved_sql]** task_sql::pg_025: question=Qual é o registro mais recente de consumo médio por lote na fazenda Parousia, trazendo dia, valor e nota de qualidade? || sql=SELECT 
  l.name AS lote,
  m.date_record AS dia,
  m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'consumo_medio'
ORDER BY l.id, m.date_record DESC; (Task: pg_025)
- **[stage_metrics]** task_metrics::pg_025: {"planner_ms": 3955.59, "sql_generator_ms": 4650.14, "executor_repair_ms": 118.99} (Task: pg_025)
- **[lote_id]** Lote A: 17 (Task: pg_026)
- **[farm_id]** Parousia: 1 (Task: pg_026)
- **[solved_sql]** task_sql::pg_026: question=Quais são os valores mais recentes de cada indicador complementar disponível? || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS valor,
  m.date_record AS data
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
ORDER BY l.id, m.date_record DESC; (Task: pg_026)
- **[stage_metrics]** task_metrics::pg_026: {"planner_ms": 2971.47, "sql_generator_ms": 3673.31, "executor_repair_ms": 120.4} (Task: pg_026)
- **[stage_metrics]** task_metrics::pg_027: {"planner_ms": 2814.12, "sql_generator_ms": 3859.34, "executor_repair_llm_ms": 2222.93, "executor_repair_attempts": 2.0, "executor_repair_ms": 4534.29} (Task: pg_027)
- **[lote_id]** Lote A: 17 (Task: pg_028)
- **[lote_id]** Lote B: 18 (Task: pg_028)
- **[lote_id]** Lote C: 19 (Task: pg_028)
- **[solved_sql]** task_sql::pg_028: question=Para cada indicador complementar, mostre a diferença entre o valor mais recente e o valor imediatamente anterior. || sql=WITH historico AS (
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
ORDER BY h.atributo; (Task: pg_028)
- **[stage_metrics]** task_metrics::pg_028: {"planner_ms": 3428.18, "sql_generator_ms": 5228.5, "executor_repair_ms": 111.65} (Task: pg_028)
- **[lote_id]** Lote A: 17 (Task: pg_029)
- **[lote_id]** Lote B: 18 (Task: pg_029)
- **[lote_id]** Lote C: 19 (Task: pg_029)
- **[solved_sql]** task_sql::pg_029: question=Quais indicadores complementares têm valor mais recente acima da média histórica do próprio indicador? || sql=SELECT m.id_kpi_mea, k.name_kpi, AVG(m.value) AS avg_value
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
GROUP BY m.id_kpi_mea, k.name_kpi; (Task: pg_029)
- **[stage_metrics]** task_metrics::pg_029: {"planner_ms": 3541.22, "sql_generator_ms": 6001.61, "executor_repair_ms": 113.49, "executor_repair_llm_ms": 3489.24, "executor_repair_attempts": 2.0} (Task: pg_029)
- **[lote_id]** Lote A: 17 (Task: pg_030)
- **[lote_id]** Lote B: 18 (Task: pg_030)
- **[lote_id]** Lote C: 19 (Task: pg_030)
- **[solved_sql]** task_sql::pg_030: question=No histórico complementar, quais foram os três maiores registros já observados, com indicador, data e valor? || sql=SELECT
  d.atributo AS indicador,
  d.data_ref AS data,
  d.value AS valor
FROM public.dado_complementar d
WHERE d.id IN (
  SELECT id
  FROM public.dado_complementar
  ORDER BY value DESC, data_ref DESC
  LIMIT 3
); (Task: pg_030)
- **[stage_metrics]** task_metrics::pg_030: {"planner_ms": 2566.07, "sql_generator_ms": 3632.1, "executor_repair_ms": 113.24} (Task: pg_030)
- **[KPI ID]** Producao: 104 (Task: pg_001)
- **[Farm ID]** Parousia: 1 (Task: pg_001)
- **[Lote ID]** Lote A: 17 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Quais foram os valores de produção do Lote A da fazenda Parousia entre 1 e 7 de janeiro de 2026, mostrando dia e valor? || sql=SELECT measure.date_record AS dia, measure.value AS valor
FROM public.measure
JOIN public.farm ON farm.id = measure.farm_id
JOIN public.lote ON lote.id = measure.lote_id
JOIN public.kpi ON kpi.id = measure.id_kpi_mea
WHERE farm.name = 'Parousia'
  AND lote.name = 'Lote A'
  AND kpi.name_kpi = 'Producao'
  AND measure.date_record >= DATE '2026-01-01'
  AND measure.date_record < DATE '2026-01-08'; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 4154.45, "sql_generator_ms": 4986.63, "executor_repair_ms": 114.12} (Task: pg_001)
- **[Lote ID]** Lote C: 19 (Task: pg_002)
- **[Farm ID]** Parousia: 1 (Task: pg_002)
- **[solved_sql]** task_sql::pg_002: question=Mostre os registros de consumo do Lote C da fazenda Parousia no mês de fevereiro de 2026, com dia e valor. || sql=SELECT 
  m.date_record AS data,
  m.value AS valor
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE l.name = 'Lote C'
  AND k.name_kpi = 'Consumo'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_002)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 4079.44, "sql_generator_ms": 2883.45, "executor_repair_ms": 116.61} (Task: pg_002)
- **[Farm ID]** Parousia: 1 (Task: pg_003)
- **[Lote ID]** Lote E: 20 (Task: pg_003)
- **[solved_sql]** task_sql::pg_003: question=Qual foi o maior valor diário de receita do leite no Lote E da fazenda Parousia em fevereiro de 2026? || sql=SELECT MAX(m.value) AS maior_valor_diario
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote E'
  AND k.name_kpi = 'Receita do Leite'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_003)
- **[stage_metrics]** task_metrics::pg_003: {"planner_ms": 4075.3, "sql_generator_ms": 6068.18, "executor_repair_ms": 125.27} (Task: pg_003)
- **[KPI ID]** preco_leite: 106 (Task: pg_004)
- **[Farm ID]** Parousia: 1 (Task: pg_004)
- **[Lote ID]** Lote B: 18 (Task: pg_004)
- **[solved_sql]** task_sql::pg_004: question=Liste os dias em que o preço do leite ficou acima de 2,0 no Lote B da fazenda Parousia em janeiro de 2026. || sql=SELECT m.date_record AS data_registro,
       l.name AS lote,
       SUM(m.value) AS total_feed_cost
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name IN ('Lote B', 'Lote C')
  AND k.name_kpi = 'Total Feed Cost'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
GROUP BY m.date_record, l.name
ORDER BY m.date_record; (Task: pg_004)
- **[stage_metrics]** task_metrics::pg_004: {"planner_ms": 4024.55, "sql_generator_ms": 5538.29, "executor_repair_llm_ms": 3020.98, "executor_repair_attempts": 1.0, "executor_repair_ms": 3255.08} (Task: pg_004)
- **[Lote ID]** Lote A: 17 (Task: pg_005)
- **[Lote ID]** Lote B: 18 (Task: pg_005)
- **[Lote ID]** Lote C: 19 (Task: pg_005)
- **[Lote ID]** Lote E: 21 (Task: pg_005)
- **[solved_sql]** task_sql::pg_005: question=Entre os lotes A, B, C e E da fazenda Parousia, qual teve o maior valor de produção em todo fevereiro de 2026? || sql=SELECT 
    l.name AS lote,
    m.date_record AS data_registro,
    SUM(m.value) AS valor_total
FROM 
    public.measure m
JOIN 
    public.farm f ON f.id = m.farm_id
JOIN 
    public.kpi k ON k.id = m.id_kpi_mea
JOIN 
    public.lote l ON l.id = m.lote_id
WHERE 
    f.name = 'Parousia'
    AND k.name_kpi = 'Producao'
    AND m.date_record >= DATE '2026-02-01'
    AND m.date_record < DATE '2026-03-01'
    AND l.name IN ('Lote A', 'Lote B', 'Lote C', 'Lote E')
GROUP BY 
    l.name, m.date_record
ORDER BY 
    valor_total DESC
LIMIT 1; (Task: pg_005)
- **[stage_metrics]** task_metrics::pg_005: {"planner_ms": 4528.84, "sql_generator_ms": 6550.95, "executor_repair_llm_ms": 3316.49, "executor_repair_attempts": 1.0, "executor_repair_ms": 3542.47} (Task: pg_005)
- **[KPI ID]** Producao: 104 (Task: pg_006)
- **[Farm ID]** Parousia: 1 (Task: pg_006)
- **[solved_sql]** task_sql::pg_006: question=Qual é o valor mais recente de produção de cada lote da fazenda Parousia? || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS valor,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
ORDER BY l.id, m.date_record DESC; (Task: pg_006)
- **[stage_metrics]** task_metrics::pg_006: {"planner_ms": 3481.61, "sql_generator_ms": 4601.72, "executor_repair_ms": 115.96} (Task: pg_006)
- **[KPI ID]** Consumo: 105 (Task: pg_007)
- **[Farm ID]** Parousia: 1 (Task: pg_007)
- **[Lote ID]** Lote A: 17 (Task: pg_007)
- **[Lote ID]** Lote C: 19 (Task: pg_007)
- **[Lote ID]** Lote E: 21 (Task: pg_007)
- **[solved_sql]** task_sql::pg_007: question=Qual foi o último valor de consumo registrado nos lotes A, C e E da fazenda Parousia? || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.date_record AS data,
  m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Consumo'
  AND l.name IN ('Lote A', 'Lote C', 'Lote E')
ORDER BY l.id, m.date_record DESC; (Task: pg_007)
- **[stage_metrics]** task_metrics::pg_007: {"planner_ms": 4252.31, "sql_generator_ms": 3020.0, "executor_repair_ms": 105.91} (Task: pg_007)
- **[Farm ID]** Parousia: 1 (Task: pg_008)
- **[solved_sql]** task_sql::pg_008: question=No cenário mais recente da fazenda Parousia, quais lotes estão com valor zero para algum indicador? || sql=WITH latest_per_lote AS (
  SELECT DISTINCT ON (l.id)
    l.name AS lote,
    m.date_record AS data_registro,
    m.value AS valor
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.lote l ON l.id = m.lote_id
  WHERE f.name = 'Parousia'
  ORDER BY l.id, m.date_record DESC
)
SELECT
  x.lote,
  x.data_registro,
  x.valor
FROM latest_per_lote x
WHERE x.valor = 0; (Task: pg_008)
- **[stage_metrics]** task_metrics::pg_008: {"planner_ms": 3503.85, "sql_generator_ms": 5777.2, "executor_repair_llm_ms": 2822.99, "executor_repair_attempts": 4.0, "executor_repair_ms": 120.85} (Task: pg_008)
- **[Farm ID]** Parousia: 1 (Task: pg_009)
- **[KPI ID]** preco_leite: 106 (Task: pg_009)
- **[solved_sql]** task_sql::pg_009: question=Entre os lotes da fazenda Parousia, qual possui o maior valor mais recente de preço do leite? || sql=WITH latest_per_lote AS (
  SELECT DISTINCT ON (l.id)
    l.name AS lote,
    m.date_record AS data_registro,
    m.value AS valor
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.lote l ON l.id = m.lote_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  WHERE f.name = 'Parousia'
    AND k.name_kpi = 'preco_leite'
  ORDER BY l.id, m.date_record DESC
)
SELECT
  x.lote,
  x.data_registro,
  x.valor
FROM latest_per_lote x
ORDER BY x.valor DESC, x.data_registro DESC
LIMIT 1; (Task: pg_009)
- **[stage_metrics]** task_metrics::pg_009: {"planner_ms": 3763.51, "sql_generator_ms": 3390.55, "executor_repair_ms": 112.75} (Task: pg_009)
- **[Lote ID]** Lote A: 17 (Task: pg_010)
- **[Farm ID]** Parousia: 1 (Task: pg_010)
- **[solved_sql]** task_sql::pg_010: question=Mostre o último valor de gordura e proteína do Lote A da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  k.name_kpi AS metrica,
  m.value AS valor,
  m.date_record AS data
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote A'
  AND k.name_kpi IN ('fat', 'pro')
ORDER BY l.id, m.date_record DESC; (Task: pg_010)
- **[stage_metrics]** task_metrics::pg_010: {"planner_ms": 4687.12, "sql_generator_ms": 2916.77, "executor_repair_ms": 124.6} (Task: pg_010)
- **[KPI ID]** Producao: 104 (Task: pg_011)
- **[Farm ID]** Parousia: 1 (Task: pg_011)
- **[solved_sql]** task_sql::pg_011: question=Qual foi o total mensal de produção por lote da fazenda Parousia em janeiro e fevereiro de 2026? || sql=SELECT 
  l.name AS lote,
  DATE_TRUNC('month', m.date_record)::date AS mes,
  SUM(m.value) AS total_producao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'
GROUP BY l.name, mes
ORDER BY mes; (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_011: {"planner_ms": 4628.06, "sql_generator_ms": 3160.46, "executor_repair_ms": 106.09} (Task: pg_011)
- **[Farm ID]** Parousia: 1 (Task: pg_012)
- **[Lote ID]** Lote B: 18 (Task: pg_012)
- **[solved_sql]** task_sql::pg_012: question=Como ficou a média mensal de consumo do Lote B da fazenda Parousia em janeiro e fevereiro de 2026? || sql=SELECT DATE_TRUNC('month', m.date_record)::date AS mes,
       AVG(m.value) AS media_consumo
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote B'
  AND k.name_kpi = 'Consumo'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'
GROUP BY mes
ORDER BY mes; (Task: pg_012)
- **[stage_metrics]** task_metrics::pg_012: {"planner_ms": 5046.19, "sql_generator_ms": 3124.13, "executor_repair_ms": 115.17} (Task: pg_012)
- **[Farm ID]** Parousia: 1 (Task: pg_013)
- **[KPI ID]** Feed Cost: 107 (Task: pg_013)
- **[solved_sql]** task_sql::pg_013: question=Em fevereiro de 2026 na fazenda Parousia, qual lote teve a maior média de custo de alimentação? || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_custo_alimentacao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Cost'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY media_custo_alimentacao DESC; (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_013: {"planner_ms": 4506.51, "sql_generator_ms": 4562.39, "executor_repair_ms": 114.07} (Task: pg_013)
- **[KPI ID]** Animais: 103 (Task: pg_014)
- **[Farm ID]** Parousia: 1 (Task: pg_014)
- **[solved_sql]** task_sql::pg_014: question=Quantos registros mensais entraram no cálculo de animais por lote em janeiro de 2026 na fazenda Parousia? || sql=SELECT l.name AS lote,
       m.date_record AS data_registro,
       COUNT(m.id) AS registros_mensais
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Animais'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
GROUP BY l.name, m.date_record
ORDER BY l.name, m.date_record; (Task: pg_014)
- **[stage_metrics]** task_metrics::pg_014: {"planner_ms": 4459.09, "sql_generator_ms": 5428.7, "executor_repair_ms": 112.58} (Task: pg_014)
- **[Lote ID]** Lote C: 19 (Task: pg_015)
- **[Lote ID]** Lote E: 20 (Task: pg_015)
- **[solved_sql]** task_sql::pg_015: question=Compare o total mensal de consumo médio entre Lote C e Lote E em fevereiro de 2026 na fazenda Parousia. || sql=WITH consumo_mensal AS (
  SELECT l.name AS lote,
         DATE_TRUNC('month', m.date_record)::date AS mes,
         SUM(m.value) AS total_consumo_medio
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  JOIN public.lote l ON l.id = m.lote_id
  WHERE f.name = 'Parousia'
    AND l.name IN ('Lote C', 'Lote E')
    AND k.name_kpi = 'consumo_medio'
    AND DATE_TRUNC('month', m.date_record) = DATE '2026-02-01'
  GROUP BY l.name, mes
)
SELECT cm.lote,
       cm.mes,
       cm.total_consumo_medio
FROM consumo_mensal cm
ORDER BY cm.mes, cm.lote; (Task: pg_015)
- **[stage_metrics]** task_metrics::pg_015: {"planner_ms": 4678.51, "sql_generator_ms": 5898.75, "executor_repair_ms": 120.22} (Task: pg_015)
- **[KPI ID]** Producao: 104 (Task: pg_016)
- **[Farm ID]** Parousia: 1 (Task: pg_016)
- **[solved_sql]** task_sql::pg_016: question=Quais foram os 3 maiores registros de produção em fevereiro de 2026 na fazenda Parousia? || sql=SELECT 
    l.name AS lote,
    m.date_record AS data_registro,
    m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
ORDER BY m.value DESC, m.date_record DESC
LIMIT 3; (Task: pg_016)
- **[stage_metrics]** task_metrics::pg_016: {"planner_ms": 4107.31, "sql_generator_ms": 3172.61, "executor_repair_ms": 107.91} (Task: pg_016)
- **[KPI ID]** Feed Cost: 106 (Task: pg_017)
- **[Farm ID]** Parousia: 1 (Task: pg_017)
- **[solved_sql]** task_sql::pg_017: question=Quem liderou o ranking de custo de alimentação em janeiro de 2026 na fazenda Parousia? || sql=SELECT l.name AS lote,
       m.date_record AS data_registro,
       SUM(m.value) AS total_feed_cost
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Cost'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
GROUP BY l.name, m.date_record
ORDER BY total_feed_cost DESC; (Task: pg_017)
- **[stage_metrics]** task_metrics::pg_017: {"planner_ms": 4541.96, "sql_generator_ms": 5918.96, "executor_repair_ms": 112.8} (Task: pg_017)
- **[Farm ID]** Parousia: 1 (Task: pg_018)
- **[KPI ID]** DEL: 103 (Task: pg_018)
- **[solved_sql]** task_sql::pg_018: question=Mostre os 5 maiores valores de DEL em janeiro de 2026 na fazenda Parousia, com lote e dia. || sql=SELECT m.value, m.date_record, l.name AS lote_name
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE k.name_kpi = 'DEL'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
ORDER BY m.value DESC
LIMIT 5; (Task: pg_018)
- **[stage_metrics]** task_metrics::pg_018: {"planner_ms": 3947.5, "sql_generator_ms": 3524.95, "executor_repair_ms": 121.9} (Task: pg_018)
- **[lote_id]** Lote A: 17 (Task: pg_019)
- **[lote_id]** Lote B: 18 (Task: pg_019)
- **[lote_id]** Lote C: 19 (Task: pg_019)
- **[farm_id]** Parousia: 1 (Task: pg_019)
- **[solved_sql]** task_sql::pg_019: question=No mês de fevereiro de 2026, qual lote teve o maior registro de consumo médio na fazenda Parousia? || sql=SELECT l.name AS lote,
       m.date_record AS data_registro,
       AVG(m.value) AS media_consumo
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'consumo_medio'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name, m.date_record
ORDER BY media_consumo DESC
LIMIT 1; (Task: pg_019)
- **[stage_metrics]** task_metrics::pg_019: {"planner_ms": 4020.5, "sql_generator_ms": 5984.41, "executor_repair_ms": 162.2} (Task: pg_019)
- **[kpi_id]** Producao: 104 (Task: pg_020)
- **[farm_id]** Parousia: 1 (Task: pg_020)
- **[solved_sql]** task_sql::pg_020: question=Para produção em fevereiro de 2026 na fazenda Parousia, mostre os três primeiros colocados do ranking mensal. || sql=SELECT m.id, m.id_kpi_mea, m.lote_id, m.farm_id, m.date_record, m.value
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
LIMIT 5; (Task: pg_020)
- **[stage_metrics]** task_metrics::pg_020: {"planner_ms": 4703.57, "sql_generator_ms": 5594.46, "executor_repair_ms": 115.22} (Task: pg_020)
- **[farm_id]** Parousia: 1 (Task: pg_021)
- **[kpi_id]** Producao: 104 (Task: pg_021)
- **[solved_sql]** task_sql::pg_021: question=Qual foi a média da nota de qualidade da produção por lote na fazenda Parousia em fevereiro de 2026? || sql=SELECT 
  l.name AS lote,
  AVG(m.value) AS media_nota_qualidade
FROM 
  measure m
JOIN 
  farm f ON f.id = m.farm_id
JOIN 
  lote l ON l.id = m.lote_id
JOIN 
  kpi k ON k.id = m.id_kpi_mea
WHERE 
  f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY 
  l.name
ORDER BY 
  l.name; (Task: pg_021)
- **[stage_metrics]** task_metrics::pg_021: {"planner_ms": 4258.7, "sql_generator_ms": 4263.62, "executor_repair_ms": 117.33} (Task: pg_021)
- **[KPI ID]** Feed Cost: 106 (Task: pg_022)
- **[Farm ID]** Parousia: 1 (Task: pg_022)
- **[solved_sql]** task_sql::pg_022: question=Quantas ocorrências marcadas como recomposição de histórico existem por lote para custo de alimentação na fazenda Parousia? || sql=SELECT * FROM lote LIMIT 5; (Task: pg_022)
- **[stage_metrics]** task_metrics::pg_022: {"planner_ms": 3789.5, "sql_generator_ms": 2702.73, "executor_repair_ms": 108.28} (Task: pg_022)
- **[KPI ID]** Consumo: 105 (Task: pg_023)
- **[Farm ID]** Parousia: 1 (Task: pg_023)
- **[solved_sql]** task_sql::pg_023: question=Mostre os 10 registros mais recentes de consumo com menor nota de qualidade na fazenda Parousia. || sql=SELECT
  l.name AS lote,
  m.date_record AS data,
  m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Consumo'
ORDER BY m.value ASC, m.date_record DESC
LIMIT 10; (Task: pg_023)
- **[stage_metrics]** task_metrics::pg_023: {"planner_ms": 3309.54, "sql_generator_ms": 2904.55, "executor_repair_llm_ms": 2974.16, "executor_repair_attempts": 2.0, "executor_repair_ms": 123.08} (Task: pg_023)
- **[kpi_id]** Producao: 104 (Task: pg_024)
- **[kpi_id]** DEL: 105 (Task: pg_024)
- **[farm_id]** Parousia: 1 (Task: pg_024)
- **[lote_id]** Lote A: 17 (Task: pg_024)
- **[solved_sql]** task_sql::pg_024: question=No Lote A da fazenda Parousia, compare a média da nota de qualidade entre produção e DEL. || sql=SELECT
  l.name AS lote,
  AVG(m.value) AS media_nota_qualidade
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote A'
  AND k.name_kpi IN ('Producao', 'DEL')
GROUP BY l.name, k.name_kpi
ORDER BY l.name, k.name_kpi; (Task: pg_024)
- **[stage_metrics]** task_metrics::pg_024: {"planner_ms": 3924.51, "sql_generator_ms": 7024.5, "executor_repair_ms": 118.03} (Task: pg_024)
- **[stage_metrics]** task_metrics::pg_025: {"planner_ms": 3457.57, "sql_generator_ms": 7877.9, "executor_repair_ms": 59.45, "executor_repair_llm_ms": 3120.88, "executor_repair_attempts": 2.0} (Task: pg_025)
- **[lote_id]** Lote A: 17 (Task: pg_026)
- **[farm_id]** Parousia: 1 (Task: pg_026)
- **[solved_sql]** task_sql::pg_026: question=Quais são os valores mais recentes de cada indicador complementar disponível? || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS valor,
  m.date_record AS data
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
ORDER BY l.id, m.date_record DESC; (Task: pg_026)
- **[stage_metrics]** task_metrics::pg_026: {"planner_ms": 3789.15, "sql_generator_ms": 3852.81, "executor_repair_ms": 109.41} (Task: pg_026)
- **[lote_id]** Lote A: 17 (Task: pg_027)
- **[farm_id]** Parousia: 1 (Task: pg_027)
- **[solved_sql]** task_sql::pg_027: question=Qual indicador complementar teve o maior valor na data mais recente disponível para ele? || sql=SELECT
  d.atributo AS indicador,
  d.data_ref AS data,
  d.value AS valor
FROM public.dado_complementar d
JOIN (
  SELECT atributo, MAX(data_ref) AS max_data_ref
  FROM public.dado_complementar
  GROUP BY atributo
) latest ON d.atributo = latest.atributo AND d.data_ref = latest.max_data_ref
ORDER BY d.value DESC, d.atributo
LIMIT 1; (Task: pg_027)
- **[stage_metrics]** task_metrics::pg_027: {"planner_ms": 2473.75, "sql_generator_ms": 4639.73, "executor_repair_ms": 112.73} (Task: pg_027)
- **[lote_id]** Lote A: 17 (Task: pg_028)
- **[farm_id]** Parousia: 1 (Task: pg_028)
- **[solved_sql]** task_sql::pg_028: question=Para cada indicador complementar, mostre a diferença entre o valor mais recente e o valor imediatamente anterior. || sql=WITH historico AS (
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
ORDER BY h.atributo; (Task: pg_028)
- **[stage_metrics]** task_metrics::pg_028: {"planner_ms": 3517.99, "sql_generator_ms": 5513.92, "executor_repair_ms": 131.1} (Task: pg_028)
- **[lote_id]** Lote A: 17 (Task: pg_029)
- **[farm_id]** Parousia: 1 (Task: pg_029)
- **[solved_sql]** task_sql::pg_029: question=Quais indicadores complementares têm valor mais recente acima da média histórica do próprio indicador? || sql=SELECT m.id_kpi_mea, k.name_kpi, l.name AS lote_name, m.date_record, m.value
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
ORDER BY m.lote_id, m.date_record DESC; (Task: pg_029)
- **[stage_metrics]** task_metrics::pg_029: {"planner_ms": 3650.36, "sql_generator_ms": 5496.76, "executor_repair_ms": 125.52} (Task: pg_029)
- **[lote_id]** Lote A: 17 (Task: pg_030)
- **[lote_id]** Lote B: 18 (Task: pg_030)
- **[lote_id]** Lote C: 19 (Task: pg_030)
- **[solved_sql]** task_sql::pg_030: question=No histórico complementar, quais foram os três maiores registros já observados, com indicador, data e valor? || sql=SELECT
  d.atributo AS indicador,
  d.data_ref AS data,
  d.value AS valor
FROM public.dado_complementar d
ORDER BY d.value DESC, d.data_ref DESC
LIMIT 3; (Task: pg_030)
- **[stage_metrics]** task_metrics::pg_030: {"planner_ms": 2353.4, "sql_generator_ms": 3310.29, "executor_repair_ms": 118.27} (Task: pg_030)
- **[KPI ID]** Producao: 104 (Task: pg_001)
- **[Farm ID]** Parousia: 1 (Task: pg_001)
- **[Lote ID]** Lote A: 17 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Quais foram os valores de produção do Lote A da fazenda Parousia entre 1 e 7 de janeiro de 2026, mostrando dia e valor? || sql=SELECT m.date_record AS dia, m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote A'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-01-08'; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 4125.88, "sql_generator_ms": 4958.94, "executor_repair_ms": 114.4} (Task: pg_001)
- **[Lote ID]** Lote C: 19 (Task: pg_002)
- **[Farm ID]** Parousia: 1 (Task: pg_002)
- **[solved_sql]** task_sql::pg_002: question=Mostre os registros de consumo do Lote C da fazenda Parousia no mês de fevereiro de 2026, com dia e valor. || sql=SELECT * FROM measure m
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE l.name = 'Lote C'
  AND k.name_kpi = 'Consumo'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
LIMIT 5; (Task: pg_002)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 3683.78, "sql_generator_ms": 4656.15, "executor_repair_ms": 117.04} (Task: pg_002)
- **[Lote ID]** Lote E: 19 (Task: pg_003)
- **[Farm ID]** Parousia: 1 (Task: pg_003)
- **[solved_sql]** task_sql::pg_003: question=Qual foi o maior valor diário de receita do leite no Lote E da fazenda Parousia em fevereiro de 2026? || sql=SELECT MAX(m.value) AS valor_maximo
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Receita do Leite'
  AND l.name = 'Lote E'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_003)
- **[stage_metrics]** task_metrics::pg_003: {"planner_ms": 4184.28, "sql_generator_ms": 5904.85, "executor_repair_ms": 105.62} (Task: pg_003)
- **[Farm ID]** Parousia: 1 (Task: pg_004)
- **[Lote ID]** Lote B: 18 (Task: pg_004)
- **[solved_sql]** task_sql::pg_004: question=Liste os dias em que o preço do leite ficou acima de 2,0 no Lote B da fazenda Parousia em janeiro de 2026. || sql=SELECT m.date_record AS data_registro,
       l.name AS lote,
       SUM(m.value) AS total_feed_cost
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND (l.name = 'Lote B' OR l.name = 'Lote C')
  AND k.name_kpi = 'Total Feed Cost'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
GROUP BY m.date_record, l.name
HAVING SUM(m.value) > 2.0
ORDER BY m.date_record; (Task: pg_004)
- **[stage_metrics]** task_metrics::pg_004: {"planner_ms": 4034.73, "sql_generator_ms": 8359.95, "executor_repair_llm_ms": 3170.81, "executor_repair_attempts": 1.0, "executor_repair_ms": 3390.45} (Task: pg_004)
- **[Lote ID]** Lote A: 17 (Task: pg_005)
- **[Lote ID]** Lote B: 18 (Task: pg_005)
- **[Lote ID]** Lote C: 19 (Task: pg_005)
- **[Lote ID]** Lote E: 20 (Task: pg_005)
- **[solved_sql]** task_sql::pg_005: question=Entre os lotes A, B, C e E da fazenda Parousia, qual teve o maior valor de produção em todo fevereiro de 2026? || sql=SELECT l.name AS lote,
       m.date_record AS data_registro,
       m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
  AND l.name IN ('Lote A', 'Lote B', 'Lote C', 'Lote E')
GROUP BY l.name, m.date_record, m.value
ORDER BY SUM(m.value) DESC
LIMIT 1; (Task: pg_005)
- **[stage_metrics]** task_metrics::pg_005: {"planner_ms": 4556.01, "sql_generator_ms": 3346.93, "executor_repair_llm_ms": 3262.01, "executor_repair_attempts": 1.0, "executor_repair_ms": 3439.95} (Task: pg_005)
- **[KPI ID]** Producao: 104 (Task: pg_006)
- **[Farm ID]** Parousia: 1 (Task: pg_006)
- **[solved_sql]** task_sql::pg_006: question=Qual é o valor mais recente de produção de cada lote da fazenda Parousia? || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS valor,
  m.date_record AS data
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
ORDER BY l.id, m.date_record DESC; (Task: pg_006)
- **[stage_metrics]** task_metrics::pg_006: {"planner_ms": 3473.95, "sql_generator_ms": 4657.84, "executor_repair_ms": 109.22} (Task: pg_006)
- **[KPI ID]** Consumo: 105 (Task: pg_007)
- **[Farm ID]** Parousia: 1 (Task: pg_007)
- **[Lote ID]** Lote A: 17 (Task: pg_007)
- **[Lote ID]** Lote C: 19 (Task: pg_007)
- **[Lote ID]** Lote E: 21 (Task: pg_007)
- **[solved_sql]** task_sql::pg_007: question=Qual foi o último valor de consumo registrado nos lotes A, C e E da fazenda Parousia? || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.date_record AS data,
  m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Consumo'
  AND l.name IN ('Lote A', 'Lote C', 'Lote E')
ORDER BY l.id, m.date_record DESC; (Task: pg_007)
- **[stage_metrics]** task_metrics::pg_007: {"planner_ms": 4229.34, "sql_generator_ms": 2949.3, "executor_repair_ms": 100.9} (Task: pg_007)
- **[Farm ID]** Parousia: 1 (Task: pg_008)
- **[solved_sql]** task_sql::pg_008: question=No cenário mais recente da fazenda Parousia, quais lotes estão com valor zero para algum indicador? || sql=WITH latest_per_lote AS (
  SELECT DISTINCT ON (l.id)
    l.name AS lote,
    m.date_record AS data_registro,
    m.value AS valor
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.lote l ON l.id = m.lote_id
  WHERE f.name = 'Parousia'
    AND m.value = 0
  ORDER BY l.id, m.date_record DESC
)
SELECT
  x.lote,
  x.data_registro,
  x.valor
FROM latest_per_lote x
ORDER BY x.data_registro DESC; (Task: pg_008)
- **[stage_metrics]** task_metrics::pg_008: {"planner_ms": 3324.4, "sql_generator_ms": 2963.74, "executor_repair_ms": 115.53} (Task: pg_008)
- **[Farm ID]** Parousia: 1 (Task: pg_009)
- **[solved_sql]** task_sql::pg_009: question=Entre os lotes da fazenda Parousia, qual possui o maior valor mais recente de preço do leite? || sql=WITH latest_per_lote AS (
  SELECT DISTINCT ON (l.id)
    l.name AS lote,
    m.date_record AS data_registro,
    m.value AS valor
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.lote l ON l.id = m.lote_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  WHERE f.name = 'Parousia'
    AND k.name_kpi = 'preco_leite'
  ORDER BY l.id, m.date_record DESC
)
SELECT
  x.lote,
  x.data_registro,
  x.valor
FROM latest_per_lote x
ORDER BY x.valor DESC, x.data_registro DESC
LIMIT 1; (Task: pg_009)
- **[stage_metrics]** task_metrics::pg_009: {"planner_ms": 3744.98, "sql_generator_ms": 3350.53, "executor_repair_ms": 117.64} (Task: pg_009)
- **[Lote ID]** Lote A: 17 (Task: pg_010)
- **[Farm ID]** Parousia: 1 (Task: pg_010)
- **[solved_sql]** task_sql::pg_010: question=Mostre o último valor de gordura e proteína do Lote A da fazenda Parousia. || sql=SELECT DISTINCT ON (m.id_kpi_mea)
  m.date_record AS data,
  m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote A'
  AND (k.name_kpi = 'fat' OR k.name_kpi = 'pro')
ORDER BY m.id_kpi_mea, m.date_record DESC; (Task: pg_010)
- **[stage_metrics]** task_metrics::pg_010: {"planner_ms": 4012.11, "sql_generator_ms": 7085.91, "executor_repair_ms": 113.66} (Task: pg_010)
- **[KPI ID]** Producao: 104 (Task: pg_011)
- **[Farm ID]** Parousia: 1 (Task: pg_011)
- **[solved_sql]** task_sql::pg_011: question=Qual foi o total mensal de produção por lote da fazenda Parousia em janeiro e fevereiro de 2026? || sql=SELECT 
  l.name AS lote,
  DATE_TRUNC('month', m.date_record)::date AS mes,
  SUM(m.value) AS total_producao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'
GROUP BY l.name, mes
ORDER BY mes; (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_011: {"planner_ms": 4592.77, "sql_generator_ms": 3292.6, "executor_repair_ms": 112.24} (Task: pg_011)
- **[Lote ID]** Lote B: 18 (Task: pg_012)
- **[Farm ID]** Parousia: 1 (Task: pg_012)
- **[solved_sql]** task_sql::pg_012: question=Como ficou a média mensal de consumo do Lote B da fazenda Parousia em janeiro e fevereiro de 2026? || sql=SELECT DATE_TRUNC('month', m.date_record)::date AS mes,
       AVG(m.value) AS media_consumo
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote B'
  AND k.name_kpi = 'Consumo'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'
GROUP BY mes
ORDER BY mes; (Task: pg_012)
- **[stage_metrics]** task_metrics::pg_012: {"planner_ms": 4718.18, "sql_generator_ms": 3216.99, "executor_repair_ms": 103.31} (Task: pg_012)
- **[Farm ID]** Parousia: 1 (Task: pg_013)
- **[Lote ID]** Lote A: 17 (Task: pg_013)
- **[Lote ID]** Lote B: 18 (Task: pg_013)
- **[Lote ID]** Lote C: 19 (Task: pg_013)
- **[solved_sql]** task_sql::pg_013: question=Em fevereiro de 2026 na fazenda Parousia, qual lote teve a maior média de custo de alimentação? || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_custo_alimentacao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Cost'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY media_custo_alimentacao DESC
LIMIT 1; (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_013: {"planner_ms": 4233.4, "sql_generator_ms": 3211.54, "executor_repair_ms": 112.82} (Task: pg_013)
- **[KPI ID]** Animais: 103 (Task: pg_014)
- **[Farm ID]** Parousia: 1 (Task: pg_014)
- **[solved_sql]** task_sql::pg_014: question=Quantos registros mensais entraram no cálculo de animais por lote em janeiro de 2026 na fazenda Parousia? || sql=SELECT COUNT(*) AS total_records
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Animais'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'; (Task: pg_014)
- **[stage_metrics]** task_metrics::pg_014: {"planner_ms": 4111.88, "sql_generator_ms": 4888.36, "executor_repair_ms": 114.07} (Task: pg_014)
- **[Lote ID]** Lote C: 19 (Task: pg_015)
- **[Lote ID]** Lote E: 20 (Task: pg_015)
- **[solved_sql]** task_sql::pg_015: question=Compare o total mensal de consumo médio entre Lote C e Lote E em fevereiro de 2026 na fazenda Parousia. || sql=SELECT l.name AS lote,
       DATE_TRUNC('month', m.date_record)::date AS mes,
       SUM(m.value) AS total_consumo_medio
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'consumo_medio'
  AND l.name IN ('Lote C', 'Lote E')
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name, mes
ORDER BY mes; (Task: pg_015)
- **[stage_metrics]** task_metrics::pg_015: {"planner_ms": 4435.63, "sql_generator_ms": 3266.49, "executor_repair_ms": 110.92} (Task: pg_015)
- **[KPI ID]** Producao: 104 (Task: pg_016)
- **[Farm ID]** Parousia: 1 (Task: pg_016)
- **[solved_sql]** task_sql::pg_016: question=Quais foram os 3 maiores registros de produção em fevereiro de 2026 na fazenda Parousia? || sql=SELECT 
    l.name AS lote,
    m.date_record AS data_registro,
    m.value AS valor
FROM 
    public.measure m
JOIN 
    public.farm f ON f.id = m.farm_id
JOIN 
    public.lote l ON l.id = m.lote_id
JOIN 
    public.kpi k ON k.id = m.id_kpi_mea
WHERE 
    f.name = 'Parousia'
    AND k.name_kpi = 'Producao'
    AND m.date_record >= DATE '2026-02-01'
    AND m.date_record < DATE '2026-03-01'
ORDER BY 
    m.value DESC, 
    m.date_record DESC
LIMIT 3; (Task: pg_016)
- **[stage_metrics]** task_metrics::pg_016: {"planner_ms": 3920.72, "sql_generator_ms": 3155.29, "executor_repair_ms": 121.57} (Task: pg_016)
- **[KPI ID]** Feed Cost: 106 (Task: pg_017)
- **[Farm ID]** Parousia: 1 (Task: pg_017)
- **[solved_sql]** task_sql::pg_017: question=Quem liderou o ranking de custo de alimentação em janeiro de 2026 na fazenda Parousia? || sql=SELECT l.name AS lote,
       m.date_record AS data_registro,
       SUM(m.value) AS total_feed_cost
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Cost'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
GROUP BY l.name, m.date_record
ORDER BY total_feed_cost DESC; (Task: pg_017)
- **[stage_metrics]** task_metrics::pg_017: {"planner_ms": 4039.04, "sql_generator_ms": 5755.88, "executor_repair_ms": 110.19} (Task: pg_017)
- **[KPI ID]** DEL: 104 (Task: pg_018)
- **[Farm ID]** Parousia: 1 (Task: pg_018)
- **[solved_sql]** task_sql::pg_018: question=Mostre os 5 maiores valores de DEL em janeiro de 2026 na fazenda Parousia, com lote e dia. || sql=SELECT l.name AS lote,
       m.date_record AS data_registro,
       m.value AS valor
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'DEL'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
ORDER BY m.value DESC
LIMIT 5; (Task: pg_018)
- **[stage_metrics]** task_metrics::pg_018: {"planner_ms": 3680.09, "sql_generator_ms": 3448.92, "executor_repair_ms": 102.39} (Task: pg_018)
- **[KPI]** Consumo Médio: consumo_medio (Task: pg_019)
- **[Farm ID]** Fazenda Parousia: 1 (Task: pg_019)
- **[solved_sql]** task_sql::pg_019: question=No mês de fevereiro de 2026, qual lote teve o maior registro de consumo médio na fazenda Parousia? || sql=SELECT l.name AS lote,
       m.date_record AS data_registro,
       AVG(m.value) AS media_consumo
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'consumo_medio'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name, m.date_record
ORDER BY media_consumo DESC
LIMIT 1; (Task: pg_019)
- **[stage_metrics]** task_metrics::pg_019: {"planner_ms": 4018.44, "sql_generator_ms": 5938.83, "executor_repair_ms": 121.48} (Task: pg_019)
- **[KPI ID]** Producao: 104 (Task: pg_020)
- **[Farm ID]** Parousia: 1 (Task: pg_020)
- **[solved_sql]** task_sql::pg_020: question=Para produção em fevereiro de 2026 na fazenda Parousia, mostre os três primeiros colocados do ranking mensal. || sql=SELECT 
    l.name AS lote,
    m.date_record AS data_registro,
    SUM(m.value) AS valor_producao
FROM 
    public.measure m
JOIN 
    public.farm f ON f.id = m.farm_id
JOIN 
    public.lote l ON l.id = m.lote_id
JOIN 
    public.kpi k ON k.id = m.id_kpi_mea
WHERE 
    f.name = 'Parousia'
    AND k.name_kpi = 'Producao'
    AND m.date_record >= DATE '2026-02-01'
    AND m.date_record < DATE '2026-03-01'
GROUP BY 
    l.name, m.date_record
ORDER BY 
    valor_producao DESC, m.date_record DESC
LIMIT 3; (Task: pg_020)
- **[stage_metrics]** task_metrics::pg_020: {"planner_ms": 4507.04, "sql_generator_ms": 3331.49, "executor_repair_ms": 121.62} (Task: pg_020)
- **[Farm ID]** Parousia: 1 (Task: pg_021)
- **[KPI ID]** Producao: 104 (Task: pg_021)
- **[solved_sql]** task_sql::pg_021: question=Qual foi a média da nota de qualidade da produção por lote na fazenda Parousia em fevereiro de 2026? || sql=SELECT
  l.name AS lote,
  AVG(m.value) AS media_nota_qualidade
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_021)
- **[stage_metrics]** task_metrics::pg_021: {"planner_ms": 4260.13, "sql_generator_ms": 3019.41, "executor_repair_ms": 109.36} (Task: pg_021)
- **[Farm ID]** Parousia: 1 (Task: pg_022)
- **[KPI ID]** Feed Cost: 106 (Task: pg_022)
- **[solved_sql]** task_sql::pg_022: question=Quantas ocorrências marcadas como recomposição de histórico existem por lote para custo de alimentação na fazenda Parousia? || sql=SELECT * FROM measure_event_history LIMIT 5; (Task: pg_022)
- **[stage_metrics]** task_metrics::pg_022: {"planner_ms": 3343.51, "sql_generator_ms": 4412.52, "executor_repair_ms": 110.13} (Task: pg_022)
- **[Farm ID]** Parousia: 1 (Task: pg_023)
- **[KPI]** Consumo: consumo_medio (Task: pg_023)
- **[solved_sql]** task_sql::pg_023: question=Mostre os 10 registros mais recentes de consumo com menor nota de qualidade na fazenda Parousia. || sql=SELECT
  l.name AS lote,
  m.date_record AS data,
  m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Consumo'
ORDER BY m.value ASC, m.date_record DESC
LIMIT 10; (Task: pg_023)
- **[stage_metrics]** task_metrics::pg_023: {"planner_ms": 3221.26, "sql_generator_ms": 2761.28, "executor_repair_llm_ms": 2784.88, "executor_repair_attempts": 2.0, "executor_repair_ms": 105.92} (Task: pg_023)
- **[KPI ID]** Producao: 104 (Task: pg_024)
- **[KPI ID]** DEL: 105 (Task: pg_024)
- **[Farm ID]** Parousia: 1 (Task: pg_024)
- **[Lote ID]** Lote A: 17 (Task: pg_024)
- **[solved_sql]** task_sql::pg_024: question=No Lote A da fazenda Parousia, compare a média da nota de qualidade entre produção e DEL. || sql=SELECT
  k.name_kpi AS indicador,
  AVG(m.value) AS media_nota_qualidade
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote A'
  AND k.name_kpi IN ('Producao', 'DEL')
GROUP BY k.name_kpi
ORDER BY k.name_kpi; (Task: pg_024)
- **[stage_metrics]** task_metrics::pg_024: {"planner_ms": 4090.43, "sql_generator_ms": 4220.61, "executor_repair_ms": 119.6} (Task: pg_024)
- **[stage_metrics]** task_metrics::pg_025: {"planner_ms": 3656.98, "sql_generator_ms": 5738.09, "executor_repair_ms": 59.97} (Task: pg_025)
- **[lote_id]** Lote A: 17 (Task: pg_026)
- **[farm_id]** Parousia: 1 (Task: pg_026)
- **[solved_sql]** task_sql::pg_026: question=Quais são os valores mais recentes de cada indicador complementar disponível? || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS valor,
  m.date_record AS data
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
ORDER BY l.id, m.date_record DESC; (Task: pg_026)
- **[stage_metrics]** task_metrics::pg_026: {"planner_ms": 3069.23, "sql_generator_ms": 3810.02, "executor_repair_ms": 129.19} (Task: pg_026)
- **[lote_id]** Lote A: 17 (Task: pg_027)
- **[farm_id]** Parousia: 1 (Task: pg_027)
- **[solved_sql]** task_sql::pg_027: question=Qual indicador complementar teve o maior valor na data mais recente disponível para ele? || sql=SELECT
  d.atributo AS indicador,
  d.data_ref AS data,
  d.value AS valor
FROM public.dado_complementar d
WHERE (d.atributo, d.data_ref) IN (
  SELECT atributo, MAX(data_ref)
  FROM public.dado_complementar
  GROUP BY atributo
)
ORDER BY d.value DESC, d.atributo
LIMIT 1; (Task: pg_027)
- **[stage_metrics]** task_metrics::pg_027: {"planner_ms": 2479.83, "sql_generator_ms": 4700.8, "executor_repair_ms": 102.95} (Task: pg_027)
- **[lote_id]** Lote A: 17 (Task: pg_028)
- **[farm_id]** Parousia: 1 (Task: pg_028)
- **[solved_sql]** task_sql::pg_028: question=Para cada indicador complementar, mostre a diferença entre o valor mais recente e o valor imediatamente anterior. || sql=WITH historico AS (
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
ORDER BY h.atributo; (Task: pg_028)
- **[stage_metrics]** task_metrics::pg_028: {"planner_ms": 3540.77, "sql_generator_ms": 5250.32, "executor_repair_ms": 125.3} (Task: pg_028)
- **[solved_sql]** task_sql::pg_029: question=Quais indicadores complementares têm valor mais recente acima da média histórica do próprio indicador? || sql=WITH avg_values AS (
  SELECT k.name_kpi, AVG(m.value) AS avg_value
  FROM public.measure m
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  GROUP BY k.name_kpi
),
latest_measures AS (
  SELECT DISTINCT ON (m.lote_id, m.id_kpi_mea)
    l.name AS lote,
    m.date_record AS data,
    m.value AS valor,
    k.name_kpi AS indicador
  FROM public.measure m
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  JOIN public.lote l ON l.id = m.lote_id
  ORDER BY m.lote_id, m.id_kpi_mea, m.date_record DESC
)
SELECT lm.indicador, lm.lote, lm.data, lm.valor
FROM latest_measures lm
JOIN avg_values av ON av.name_kpi = lm.indicador
WHERE lm.valor > av.avg_value
ORDER BY lm.indicador, lm.lote; (Task: pg_029)
- **[stage_metrics]** task_metrics::pg_029: {"planner_ms": 3612.04, "sql_generator_ms": 5294.44, "executor_repair_ms": 123.2} (Task: pg_029)
- **[lote_id]** Lote A: 17 (Task: pg_030)
- **[lote_id]** Lote B: 18 (Task: pg_030)
- **[lote_id]** Lote C: 19 (Task: pg_030)
- **[solved_sql]** task_sql::pg_030: question=No histórico complementar, quais foram os três maiores registros já observados, com indicador, data e valor? || sql=SELECT
  d.atributo AS indicador,
  d.data_ref AS data,
  d.value AS valor
FROM public.dado_complementar d
ORDER BY d.value DESC, d.data_ref DESC
LIMIT 3; (Task: pg_030)
- **[stage_metrics]** task_metrics::pg_030: {"planner_ms": 2412.67, "sql_generator_ms": 3235.14, "executor_repair_ms": 112.96} (Task: pg_030)
- **[KPI ID]** Producao: 104 (Task: pg_001)
- **[Farm ID]** Parousia: 1 (Task: pg_001)
- **[Lote ID]** Lote A: 17 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Quais foram os valores de produção do Lote A da fazenda Parousia entre 1 e 7 de janeiro de 2026, mostrando dia e valor? || sql=SELECT m.date_record AS dia, m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote A'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-01-08'; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 4198.37, "sql_generator_ms": 4918.37, "executor_repair_ms": 128.44} (Task: pg_001)
- **[Lote ID]** Lote C: 19 (Task: pg_002)
- **[Farm ID]** Parousia: 1 (Task: pg_002)
- **[solved_sql]** task_sql::pg_002: question=Mostre os registros de consumo do Lote C da fazenda Parousia no mês de fevereiro de 2026, com dia e valor. || sql=SELECT * FROM measure m
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE l.name = 'Lote C'
  AND k.name_kpi = 'Consumo'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
LIMIT 5; (Task: pg_002)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 3581.58, "sql_generator_ms": 6796.81, "executor_repair_ms": 108.06} (Task: pg_002)
- **[Lote ID]** Lote E: 19 (Task: pg_003)
- **[Farm ID]** Parousia: 1 (Task: pg_003)
- **[solved_sql]** task_sql::pg_003: question=Qual foi o maior valor diário de receita do leite no Lote E da fazenda Parousia em fevereiro de 2026? || sql=SELECT MAX(m.value) AS maior_valor_diario
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote E'
  AND k.name_kpi = 'Receita do Leite'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_003)
- **[stage_metrics]** task_metrics::pg_003: {"planner_ms": 4139.44, "sql_generator_ms": 3141.3, "executor_repair_ms": 114.64} (Task: pg_003)
- **[Farm ID]** Parousia: 1 (Task: pg_004)
- **[Lote ID]** Lote B: 18 (Task: pg_004)
- **[solved_sql]** task_sql::pg_004: question=Liste os dias em que o preço do leite ficou acima de 2,0 no Lote B da fazenda Parousia em janeiro de 2026. || sql=SELECT m.date_record, m.value
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote B'
  AND k.name_kpi = 'Preço do Leite'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
  AND m.value > 2.0
LIMIT 5; (Task: pg_004)
- **[stage_metrics]** task_metrics::pg_004: {"planner_ms": 4058.38, "sql_generator_ms": 5562.45, "executor_repair_llm_ms": 3154.92, "executor_repair_attempts": 4.0, "executor_repair_ms": 13065.95, "executor_empty_accepted": 1.0} (Task: pg_004)
- **[Lote ID]** Lote A: 17 (Task: pg_005)
- **[Lote ID]** Lote B: 18 (Task: pg_005)
- **[Lote ID]** Lote C: 19 (Task: pg_005)
- **[Lote ID]** Lote E: 20 (Task: pg_005)
- **[Farm ID]** Parousia: 1 (Task: pg_005)
- **[solved_sql]** task_sql::pg_005: question=Entre os lotes A, B, C e E da fazenda Parousia, qual teve o maior valor de produção em todo fevereiro de 2026? || sql=SELECT l.name AS lote,
       m.date_record AS data_registro,
       m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
  AND l.name IN ('Lote A', 'Lote B', 'Lote C', 'Lote E')
GROUP BY l.name, m.date_record, m.value
ORDER BY SUM(m.value) DESC
LIMIT 1; (Task: pg_005)
- **[stage_metrics]** task_metrics::pg_005: {"planner_ms": 4558.91, "sql_generator_ms": 3398.98, "executor_repair_llm_ms": 3246.31, "executor_repair_attempts": 1.0, "executor_repair_ms": 3425.86} (Task: pg_005)
- **[KPI ID]** Producao: 104 (Task: pg_006)
- **[Farm ID]** Parousia: 1 (Task: pg_006)
- **[solved_sql]** task_sql::pg_006: question=Qual é o valor mais recente de produção de cada lote da fazenda Parousia? || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS valor,
  m.date_record AS data
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
ORDER BY l.id, m.date_record DESC; (Task: pg_006)
- **[stage_metrics]** task_metrics::pg_006: {"planner_ms": 3558.54, "sql_generator_ms": 4729.5, "executor_repair_ms": 105.32} (Task: pg_006)
- **[KPI ID]** Consumo: 105 (Task: pg_007)
- **[Farm ID]** Parousia: 1 (Task: pg_007)
- **[Lote ID]** Lote A: 17 (Task: pg_007)
- **[Lote ID]** Lote C: 19 (Task: pg_007)
- **[Lote ID]** Lote E: 21 (Task: pg_007)
- **[solved_sql]** task_sql::pg_007: question=Qual foi o último valor de consumo registrado nos lotes A, C e E da fazenda Parousia? || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.date_record AS data,
  m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Consumo'
  AND l.name IN ('Lote A', 'Lote C', 'Lote E')
ORDER BY l.id, m.date_record DESC; (Task: pg_007)
- **[stage_metrics]** task_metrics::pg_007: {"planner_ms": 4267.46, "sql_generator_ms": 3080.16, "executor_repair_ms": 115.24} (Task: pg_007)
- **[Farm ID]** Parousia: 1 (Task: pg_008)
- **[solved_sql]** task_sql::pg_008: question=No cenário mais recente da fazenda Parousia, quais lotes estão com valor zero para algum indicador? || sql=SELECT DISTINCT ON (m.lote_id)
  l.name AS lote,
  m.date_record AS data_registro,
  m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND m.value = 0
ORDER BY m.lote_id, m.date_record DESC; (Task: pg_008)
- **[stage_metrics]** task_metrics::pg_008: {"planner_ms": 3481.5, "sql_generator_ms": 5405.13, "executor_repair_llm_ms": 2933.53, "executor_repair_attempts": 4.0, "executor_repair_ms": 104.0} (Task: pg_008)
- **[Farm ID]** Parousia: 1 (Task: pg_009)
- **[solved_sql]** task_sql::pg_009: question=Entre os lotes da fazenda Parousia, qual possui o maior valor mais recente de preço do leite? || sql=WITH latest_per_lote AS (
  SELECT DISTINCT ON (l.id)
    l.name AS lote,
    m.date_record AS data_registro,
    m.value AS valor
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.lote l ON l.id = m.lote_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  WHERE f.name = 'Parousia'
    AND k.name_kpi = 'preco_leite'
  ORDER BY l.id, m.date_record DESC
)
SELECT
  x.lote,
  x.data_registro,
  x.valor
FROM latest_per_lote x
ORDER BY x.valor DESC, x.data_registro DESC
LIMIT 1; (Task: pg_009)
- **[stage_metrics]** task_metrics::pg_009: {"planner_ms": 3808.2, "sql_generator_ms": 3353.38, "executor_repair_ms": 106.87} (Task: pg_009)
- **[Lote ID]** Lote A: 17 (Task: pg_010)
- **[Farm ID]** Parousia: 1 (Task: pg_010)
- **[solved_sql]** task_sql::pg_010: question=Mostre o último valor de gordura e proteína do Lote A da fazenda Parousia. || sql=SELECT DISTINCT ON (m.lote_id)
  m.value AS valor,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote A'
  AND k.name_kpi IN ('fat', 'pro')
ORDER BY m.lote_id, m.date_record DESC; (Task: pg_010)
- **[stage_metrics]** task_metrics::pg_010: {"planner_ms": 3811.87, "sql_generator_ms": 2984.66, "executor_repair_ms": 114.1} (Task: pg_010)
- **[KPI ID]** Producao: 104 (Task: pg_011)
- **[Farm ID]** Parousia: 1 (Task: pg_011)
- **[solved_sql]** task_sql::pg_011: question=Qual foi o total mensal de produção por lote da fazenda Parousia em janeiro e fevereiro de 2026? || sql=SELECT 
  l.name AS lote,
  DATE_TRUNC('month', m.date_record)::date AS mes,
  SUM(m.value) AS total_producao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'
GROUP BY l.name, mes
ORDER BY mes; (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_011: {"planner_ms": 4635.86, "sql_generator_ms": 3334.16, "executor_repair_ms": 118.47} (Task: pg_011)
- **[KPI ID]** Consumo: 105 (Task: pg_012)
- **[Farm ID]** Parousia: 1 (Task: pg_012)
- **[Lote ID]** Lote B: 18 (Task: pg_012)
- **[solved_sql]** task_sql::pg_012: question=Como ficou a média mensal de consumo do Lote B da fazenda Parousia em janeiro e fevereiro de 2026? || sql=SELECT DATE_TRUNC('month', m.date_record)::date AS mes,
       AVG(m.value) AS media_consumo
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote B'
  AND k.name_kpi = 'Consumo'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'
GROUP BY mes
ORDER BY mes; (Task: pg_012)
- **[stage_metrics]** task_metrics::pg_012: {"planner_ms": 4790.06, "sql_generator_ms": 3261.87, "executor_repair_ms": 115.36} (Task: pg_012)
- **[Farm ID]** Parousia: 1 (Task: pg_013)
- **[KPI ID]** Feed Cost: 107 (Task: pg_013)
- **[solved_sql]** task_sql::pg_013: question=Em fevereiro de 2026 na fazenda Parousia, qual lote teve a maior média de custo de alimentação? || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_custo_alimentacao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Cost'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY media_custo_alimentacao DESC
LIMIT 1; (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_013: {"planner_ms": 4325.19, "sql_generator_ms": 3220.55, "executor_repair_ms": 120.83} (Task: pg_013)
- **[KPI ID]** Animais: 103 (Task: pg_014)
- **[Farm ID]** Parousia: 1 (Task: pg_014)
- **[solved_sql]** task_sql::pg_014: question=Quantos registros mensais entraram no cálculo de animais por lote em janeiro de 2026 na fazenda Parousia? || sql=SELECT COUNT(*) AS total_records, l.name AS lote
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Animais'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
GROUP BY l.name; (Task: pg_014)
- **[stage_metrics]** task_metrics::pg_014: {"planner_ms": 4127.0, "sql_generator_ms": 4821.67, "executor_repair_ms": 115.05} (Task: pg_014)
- **[Lote ID]** Lote C: 19 (Task: pg_015)
- **[Lote ID]** Lote E: 20 (Task: pg_015)
- **[solved_sql]** task_sql::pg_015: question=Compare o total mensal de consumo médio entre Lote C e Lote E em fevereiro de 2026 na fazenda Parousia. || sql=SELECT l.name AS lote, DATE_TRUNC('month', m.date_record)::date AS mes, SUM(m.value) AS total_consumo_medio
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'consumo_medio'
  AND l.name IN ('Lote C', 'Lote E')
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name, mes
ORDER BY mes; (Task: pg_015)
- **[stage_metrics]** task_metrics::pg_015: {"planner_ms": 5025.78, "sql_generator_ms": 5990.05, "executor_repair_ms": 112.04} (Task: pg_015)
- **[KPI ID]** Producao: 104 (Task: pg_016)
- **[Farm ID]** Parousia: 1 (Task: pg_016)
- **[solved_sql]** task_sql::pg_016: question=Quais foram os 3 maiores registros de produção em fevereiro de 2026 na fazenda Parousia? || sql=SELECT 
    l.name AS lote,
    m.date_record AS data_registro,
    m.value AS valor
FROM 
    public.measure m
JOIN 
    public.farm f ON f.id = m.farm_id
JOIN 
    public.lote l ON l.id = m.lote_id
JOIN 
    public.kpi k ON k.id = m.id_kpi_mea
WHERE 
    f.name = 'Parousia'
    AND k.name_kpi = 'Producao'
    AND m.date_record >= DATE '2026-02-01'
    AND m.date_record < DATE '2026-03-01'
ORDER BY 
    m.value DESC, 
    m.date_record DESC
LIMIT 3; (Task: pg_016)
- **[stage_metrics]** task_metrics::pg_016: {"planner_ms": 4225.71, "sql_generator_ms": 3395.0, "executor_repair_ms": 118.87} (Task: pg_016)
- **[KPI ID]** Feed Cost: 106 (Task: pg_017)
- **[Farm ID]** Parousia: 1 (Task: pg_017)
- **[solved_sql]** task_sql::pg_017: question=Quem liderou o ranking de custo de alimentação em janeiro de 2026 na fazenda Parousia? || sql=SELECT l.name AS lote,
       m.date_record AS data_registro,
       SUM(m.value) AS total_feed_cost
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Cost'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
GROUP BY l.name, m.date_record
ORDER BY total_feed_cost DESC; (Task: pg_017)
- **[stage_metrics]** task_metrics::pg_017: {"planner_ms": 4390.37, "sql_generator_ms": 6230.17, "executor_repair_ms": 111.09} (Task: pg_017)
- **[KPI ID]** DEL: 104 (Task: pg_018)
- **[Farm ID]** Parousia: 1 (Task: pg_018)
- **[solved_sql]** task_sql::pg_018: question=Mostre os 5 maiores valores de DEL em janeiro de 2026 na fazenda Parousia, com lote e dia. || sql=SELECT l.name AS lote,
       m.date_record AS data,
       m.value AS valor
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'DEL'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
ORDER BY m.value DESC
LIMIT 5; (Task: pg_018)
- **[stage_metrics]** task_metrics::pg_018: {"planner_ms": 3855.46, "sql_generator_ms": 3587.69, "executor_repair_ms": 114.98} (Task: pg_018)
- **[KPI ID]** Consumo Médio: 105 (Task: pg_019)
- **[Farm ID]** Parousia: 1 (Task: pg_019)
- **[solved_sql]** task_sql::pg_019: question=No mês de fevereiro de 2026, qual lote teve o maior registro de consumo médio na fazenda Parousia? || sql=SELECT l.name AS lote,
       m.date_record AS data_registro,
       AVG(m.value) AS media_consumo
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'consumo_medio'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name, m.date_record
ORDER BY media_consumo DESC
LIMIT 1; (Task: pg_019)
- **[stage_metrics]** task_metrics::pg_019: {"planner_ms": 4226.24, "sql_generator_ms": 3276.76, "executor_repair_llm_ms": 2998.79, "executor_repair_attempts": 1.0, "executor_repair_ms": 3167.79} (Task: pg_019)
- **[KPI ID]** Producao: 104 (Task: pg_020)
- **[Farm ID]** Parousia: 1 (Task: pg_020)
- **[solved_sql]** task_sql::pg_020: question=Para produção em fevereiro de 2026 na fazenda Parousia, mostre os três primeiros colocados do ranking mensal. || sql=SELECT 
    l.name AS lote,
    m.date_record AS data_registro,
    SUM(m.value) AS valor_producao
FROM 
    public.measure m
JOIN 
    public.farm f ON f.id = m.farm_id
JOIN 
    public.lote l ON l.id = m.lote_id
JOIN 
    public.kpi k ON k.id = m.id_kpi_mea
WHERE 
    f.name = 'Parousia'
    AND k.name_kpi = 'Producao'
    AND m.date_record >= DATE '2026-02-01'
    AND m.date_record < DATE '2026-03-01'
GROUP BY 
    l.name, m.date_record
ORDER BY 
    valor_producao DESC, m.date_record DESC
LIMIT 3; (Task: pg_020)
- **[stage_metrics]** task_metrics::pg_020: {"planner_ms": 4806.06, "sql_generator_ms": 3493.68, "executor_repair_ms": 112.05} (Task: pg_020)
- **[Farm ID]** Parousia: 1 (Task: pg_021)
- **[KPI ID]** Producao: 104 (Task: pg_021)
- **[solved_sql]** task_sql::pg_021: question=Qual foi a média da nota de qualidade da produção por lote na fazenda Parousia em fevereiro de 2026? || sql=SELECT 
  l.name AS lote,
  AVG(m.value) AS media_nota_qualidade
FROM 
  measure m
JOIN 
  farm f ON f.id = m.farm_id
JOIN 
  lote l ON l.id = m.lote_id
JOIN 
  kpi k ON k.id = m.id_kpi_mea
WHERE 
  f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY 
  l.name
ORDER BY 
  l.name; (Task: pg_021)
- **[stage_metrics]** task_metrics::pg_021: {"planner_ms": 4465.91, "sql_generator_ms": 4240.97, "executor_repair_ms": 118.24} (Task: pg_021)
- **[stage_metrics]** task_metrics::pg_022: {"planner_ms": 3460.21, "sql_generator_ms": 5683.77, "executor_repair_ms": 60.43} (Task: pg_022)
- **[KPI ID]** Consumo: 105 (Task: pg_023)
- **[Farm ID]** Parousia: 1 (Task: pg_023)
- **[solved_sql]** task_sql::pg_023: question=Mostre os 10 registros mais recentes de consumo com menor nota de qualidade na fazenda Parousia. || sql=SELECT * FROM kpi WHERE name_kpi = 'Consumo'; (Task: pg_023)
- **[stage_metrics]** task_metrics::pg_023: {"planner_ms": 3321.77, "sql_generator_ms": 4381.5, "executor_repair_ms": 114.84} (Task: pg_023)
- **[Farm ID]** Parousia: 1 (Task: pg_024)
- **[Lote ID]** Lote A: 17 (Task: pg_024)
- **[solved_sql]** task_sql::pg_024: question=No Lote A da fazenda Parousia, compare a média da nota de qualidade entre produção e DEL. || sql=SELECT
  k.name_kpi AS indicador,
  AVG(m.value) AS media_nota_qualidade
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote A'
  AND k.name_kpi IN ('Producao', 'DEL')
GROUP BY k.name_kpi
ORDER BY k.name_kpi; (Task: pg_024)
- **[stage_metrics]** task_metrics::pg_024: {"planner_ms": 4128.56, "sql_generator_ms": 4780.17, "executor_repair_ms": 109.75} (Task: pg_024)
- **[KPI ID]** Consumo: 105 (Task: pg_025)
- **[Farm ID]** Parousia: 1 (Task: pg_025)
- **[solved_sql]** task_sql::pg_025: question=Qual é o registro mais recente de consumo médio por lote na fazenda Parousia, trazendo dia, valor e nota de qualidade? || sql=WITH ranked_measure AS (
  SELECT
    l.name AS lote,
    m.date_record AS dia,
    m.value AS valor,
    ROW_NUMBER() OVER (PARTITION BY l.id ORDER BY m.date_record DESC) as rn
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.lote l ON l.id = m.lote_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  WHERE f.name = 'Parousia'
    AND k.name_kpi = 'consumo_medio'
)
SELECT
  rm.lote,
  rm.dia,
  rm.valor
FROM ranked_measure rm
WHERE rm.rn = 1
ORDER BY rm.lote; (Task: pg_025)
- **[stage_metrics]** task_metrics::pg_025: {"planner_ms": 3742.34, "sql_generator_ms": 7559.74, "executor_repair_ms": 123.92} (Task: pg_025)
- **[lote_id]** Lote A: 17 (Task: pg_026)
- **[farm_id]** Parousia: 1 (Task: pg_026)
- **[solved_sql]** task_sql::pg_026: question=Quais são os valores mais recentes de cada indicador complementar disponível? || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS valor,
  m.date_record AS data
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
ORDER BY l.id, m.date_record DESC; (Task: pg_026)
- **[stage_metrics]** task_metrics::pg_026: {"planner_ms": 3104.7, "sql_generator_ms": 3781.63, "executor_repair_ms": 123.7} (Task: pg_026)
- **[lote_id]** Lote A: 17 (Task: pg_027)
- **[farm_id]** Parousia: 1 (Task: pg_027)
- **[solved_sql]** task_sql::pg_027: question=Qual indicador complementar teve o maior valor na data mais recente disponível para ele? || sql=SELECT
  d.atributo AS indicador,
  d.data_ref AS data,
  d.value AS valor
FROM public.dado_complementar d
JOIN (
  SELECT atributo, MAX(data_ref) AS max_data
  FROM public.dado_complementar
  GROUP BY atributo
) latest ON d.atributo = latest.atributo AND d.data_ref = latest.max_data
ORDER BY d.value DESC, d.atributo
LIMIT 1; (Task: pg_027)
- **[stage_metrics]** task_metrics::pg_027: {"planner_ms": 2477.03, "sql_generator_ms": 4677.2, "executor_repair_ms": 126.76} (Task: pg_027)
- **[lote_id]** Lote A: 17 (Task: pg_028)
- **[farm_id]** Parousia: 1 (Task: pg_028)
- **[solved_sql]** task_sql::pg_028: question=Para cada indicador complementar, mostre a diferença entre o valor mais recente e o valor imediatamente anterior. || sql=WITH historico AS (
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
ORDER BY h.atributo; (Task: pg_028)
- **[stage_metrics]** task_metrics::pg_028: {"planner_ms": 3543.24, "sql_generator_ms": 5380.91, "executor_repair_ms": 122.09} (Task: pg_028)
- **[lote_id]** Lote A: 17 (Task: pg_029)
- **[farm_id]** Parousia: 1 (Task: pg_029)
- **[solved_sql]** task_sql::pg_029: question=Quais indicadores complementares têm valor mais recente acima da média histórica do próprio indicador? || sql=WITH avg_values AS (
  SELECT k.name_kpi, AVG(m.value) AS avg_value
  FROM measure m
  JOIN kpi k ON k.id = m.id_kpi_mea
  GROUP BY k.name_kpi
),
latest_measure AS (
  SELECT DISTINCT ON (m.lote_id, m.id_kpi_mea)
    l.name AS lote,
    m.date_record AS data,
    m.value AS valor,
    k.name_kpi AS indicador
  FROM measure m
  JOIN kpi k ON k.id = m.id_kpi_mea
  JOIN lote l ON l.id = m.lote_id
  ORDER BY m.lote_id, m.id_kpi_mea, m.date_record DESC
)
SELECT lm.indicador, lm.lote, lm.data, lm.valor
FROM latest_measure lm
JOIN avg_values av ON av.name_kpi = lm.indicador
WHERE lm.valor > av.avg_value
ORDER BY lm.indicador, lm.lote; (Task: pg_029)
- **[stage_metrics]** task_metrics::pg_029: {"planner_ms": 3712.58, "sql_generator_ms": 5275.28, "executor_repair_ms": 141.3} (Task: pg_029)
- **[lote_id]** Lote A: 17 (Task: pg_030)
- **[lote_id]** Lote B: 18 (Task: pg_030)
- **[lote_id]** Lote C: 19 (Task: pg_030)
- **[solved_sql]** task_sql::pg_030: question=No histórico complementar, quais foram os três maiores registros já observados, com indicador, data e valor? || sql=SELECT
  d.atributo AS indicador,
  d.data_ref AS data,
  d.value AS valor
FROM public.dado_complementar d
ORDER BY d.value DESC, d.data_ref DESC
LIMIT 3; (Task: pg_030)
- **[stage_metrics]** task_metrics::pg_030: {"planner_ms": 2421.32, "sql_generator_ms": 3348.51, "executor_repair_ms": 113.19} (Task: pg_030)
- **[KPI_ID]** Producao: 104 (Task: pg_001)
- **[FARM_ID]** Parousia: 1 (Task: pg_001)
- **[LOTE_ID]** Lote A: 17 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Quais foram os valores de produção do Lote A da fazenda Parousia entre 1 e 7 de janeiro de 2026, mostrando dia e valor? || sql=SELECT m.date_record AS dia, m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote A'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-01-08'
LIMIT 5; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 4304.11, "sql_generator_ms": 5282.11, "executor_repair_ms": 123.34} (Task: pg_001)
- **[LOTE_ID]** Lote C: 19 (Task: pg_002)
- **[FARM_ID]** Parousia: 1 (Task: pg_002)
- **[solved_sql]** task_sql::pg_002: question=Mostre os registros de consumo do Lote C da fazenda Parousia no mês de fevereiro de 2026, com dia e valor. || sql=SELECT m.date_record AS data, m.value AS valor
FROM measure m
JOIN lote l ON l.id = m.lote_id
WHERE l.name = 'Lote C'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_002)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 3847.03, "sql_generator_ms": 4302.77, "executor_repair_ms": 112.65} (Task: pg_002)
- **[FARM_ID]** Parousia: 1 (Task: pg_003)
- **[LOTE_ID]** Lote E: 20 (Task: pg_003)
- **[solved_sql]** task_sql::pg_003: question=Qual foi o maior valor diário de receita do leite no Lote E da fazenda Parousia em fevereiro de 2026? || sql=SELECT MAX(m.value) AS maior_valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote E'
  AND k.name_kpi = 'Receita do Leite'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_003)
- **[stage_metrics]** task_metrics::pg_003: {"planner_ms": 4800.18, "sql_generator_ms": 6669.1, "executor_repair_ms": 115.01} (Task: pg_003)
- **[KPI_ID]** preco_leite: 106 (Task: pg_004)
- **[FARM_ID]** Parousia: 1 (Task: pg_004)
- **[LOTE_ID]** Lote B: 18 (Task: pg_004)
- **[solved_sql]** task_sql::pg_004: question=Liste os dias em que o preço do leite ficou acima de 2,0 no Lote B da fazenda Parousia em janeiro de 2026. || sql=SELECT m.date_record AS data_registro,
       l.name AS lote,
       SUM(m.value) AS total_feed_cost
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND (l.name = 'Lote B' OR l.name = 'Lote C')
  AND k.name_kpi = 'Total Feed Cost'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
GROUP BY m.date_record, l.name
HAVING SUM(CASE WHEN l.name = 'Lote B' THEN m.value ELSE 0 END) - 
       SUM(CASE WHEN l.name = 'Lote C' THEN m.value ELSE 0 END) > 0; (Task: pg_004)
- **[stage_metrics]** task_metrics::pg_004: {"planner_ms": 4340.44, "sql_generator_ms": 6069.42, "executor_repair_llm_ms": 3771.69, "executor_repair_attempts": 3.0, "executor_repair_ms": 10598.63} (Task: pg_004)
- **[FARM_ID]** Parousia: 1 (Task: pg_005)
- **[LOTE_ID]** Lote A: 17 (Task: pg_005)
- **[LOTE_ID]** Lote B: 18 (Task: pg_005)
- **[LOTE_ID]** Lote C: 19 (Task: pg_005)
- **[LOTE_ID]** Lote E: 21 (Task: pg_005)
- **[solved_sql]** task_sql::pg_005: question=Entre os lotes A, B, C e E da fazenda Parousia, qual teve o maior valor de produção em todo fevereiro de 2026? || sql=SELECT 
    l.name AS lote,
    m.date_record AS data_registro,
    m.value AS valor
FROM 
    public.measure m
JOIN 
    public.farm f ON f.id = m.farm_id
JOIN 
    public.kpi k ON k.id = m.id_kpi_mea
JOIN 
    public.lote l ON l.id = m.lote_id
WHERE 
    f.name = 'Parousia'
    AND k.name_kpi = 'Producao'
    AND m.date_record >= DATE '2026-02-01'
    AND m.date_record < DATE '2026-03-01'
    AND l.name IN ('Lote A', 'Lote B', 'Lote C', 'Lote E')
GROUP BY 
    l.name, m.date_record, m.value
ORDER BY 
    SUM(m.value) DESC
LIMIT 1; (Task: pg_005)
- **[stage_metrics]** task_metrics::pg_005: {"planner_ms": 4803.35, "sql_generator_ms": 7045.32, "executor_repair_llm_ms": 3480.57, "executor_repair_attempts": 1.0, "executor_repair_ms": 3720.12} (Task: pg_005)
- **[KPI_ID]** Producao: 104 (Task: pg_006)
- **[FARM_ID]** Parousia: 1 (Task: pg_006)
- **[solved_sql]** task_sql::pg_006: question=Qual é o valor mais recente de produção de cada lote da fazenda Parousia? || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS valor,
  m.date_record AS data
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
ORDER BY l.id, m.date_record DESC; (Task: pg_006)
- **[stage_metrics]** task_metrics::pg_006: {"planner_ms": 3695.06, "sql_generator_ms": 4909.4, "executor_repair_ms": 106.11} (Task: pg_006)
- **[KPI_ID]** Consumo: 105 (Task: pg_007)
- **[FARM_ID]** Parousia: 1 (Task: pg_007)
- **[LOTE_ID]** Lote A: 17 (Task: pg_007)
- **[LOTE_ID]** Lote C: 19 (Task: pg_007)
- **[LOTE_ID]** Lote E: 21 (Task: pg_007)
- **[solved_sql]** task_sql::pg_007: question=Qual foi o último valor de consumo registrado nos lotes A, C e E da fazenda Parousia? || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.date_record AS data,
  m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Consumo'
  AND l.name IN ('Lote A', 'Lote C', 'Lote E')
ORDER BY l.id, m.date_record DESC; (Task: pg_007)
- **[stage_metrics]** task_metrics::pg_007: {"planner_ms": 4501.28, "sql_generator_ms": 3154.68, "executor_repair_ms": 114.3} (Task: pg_007)
- **[FARM_ID]** Parousia: 1 (Task: pg_008)
- **[solved_sql]** task_sql::pg_008: question=No cenário mais recente da fazenda Parousia, quais lotes estão com valor zero para algum indicador? || sql=WITH latest_per_lote AS (
  SELECT DISTINCT ON (l.id)
    l.name AS lote,
    m.date_record AS data_registro,
    m.value AS valor
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.lote l ON l.id = m.lote_id
  WHERE f.name = 'Parousia'
    AND m.value = 0
  ORDER BY l.id, m.date_record DESC
)
SELECT
  x.lote,
  x.data_registro,
  x.valor
FROM latest_per_lote x
ORDER BY x.data_registro DESC; (Task: pg_008)
- **[stage_metrics]** task_metrics::pg_008: {"planner_ms": 3543.32, "sql_generator_ms": 3173.57, "executor_repair_ms": 122.23} (Task: pg_008)
- **[FARM_ID]** Parousia: 1 (Task: pg_009)
- **[solved_sql]** task_sql::pg_009: question=Entre os lotes da fazenda Parousia, qual possui o maior valor mais recente de preço do leite? || sql=WITH latest_per_lote AS (
  SELECT DISTINCT ON (l.id)
    l.name AS lote,
    m.date_record AS data_registro,
    m.value AS valor
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.lote l ON l.id = m.lote_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  WHERE f.name = 'Parousia'
    AND k.name_kpi = 'preco_leite'
  ORDER BY l.id, m.date_record DESC
)
SELECT
  x.lote,
  x.data_registro,
  x.valor
FROM latest_per_lote x
ORDER BY x.valor DESC, x.data_registro DESC
LIMIT 1; (Task: pg_009)
- **[stage_metrics]** task_metrics::pg_009: {"planner_ms": 3927.66, "sql_generator_ms": 3494.52, "executor_repair_ms": 109.31} (Task: pg_009)
- **[LOTE_ID]** Lote A: 17 (Task: pg_010)
- **[FARM_ID]** Parousia: 1 (Task: pg_010)
- **[solved_sql]** task_sql::pg_010: question=Mostre o último valor de gordura e proteína do Lote A da fazenda Parousia. || sql=SELECT m.date_record, m.value, k.name_kpi
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote A'
  AND k.name_kpi IN ('fat', 'pro')
ORDER BY m.date_record DESC
LIMIT 5; (Task: pg_010)
- **[stage_metrics]** task_metrics::pg_010: {"planner_ms": 4198.82, "sql_generator_ms": 6959.9, "executor_repair_ms": 123.69} (Task: pg_010)
- **[KPI_ID]** Producao: 104 (Task: pg_011)
- **[FARM_ID]** Parousia: 1 (Task: pg_011)
- **[solved_sql]** task_sql::pg_011: question=Qual foi o total mensal de produção por lote da fazenda Parousia em janeiro e fevereiro de 2026? || sql=SELECT 
  l.name AS lote,
  DATE_TRUNC('month', m.date_record)::date AS mes,
  SUM(m.value) AS total_producao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'
GROUP BY l.name, mes
ORDER BY mes; (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_011: {"planner_ms": 4916.51, "sql_generator_ms": 3439.26, "executor_repair_ms": 112.4} (Task: pg_011)
- **[KPI_ID]** Consumo: 105 (Task: pg_012)
- **[FARM_ID]** Parousia: 1 (Task: pg_012)
- **[LOTE_ID]** Lote B: 18 (Task: pg_012)
- **[solved_sql]** task_sql::pg_012: question=Como ficou a média mensal de consumo do Lote B da fazenda Parousia em janeiro e fevereiro de 2026? || sql=SELECT DATE_TRUNC('month', m.date_record)::date AS mes,
       AVG(m.value) AS media_consumo
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote B'
  AND k.name_kpi = 'Consumo'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'
GROUP BY mes
ORDER BY mes; (Task: pg_012)
- **[stage_metrics]** task_metrics::pg_012: {"planner_ms": 5013.07, "sql_generator_ms": 3385.09, "executor_repair_ms": 124.46} (Task: pg_012)
- **[FARM_ID]** Parousia: 1 (Task: pg_013)
- **[KPI_ID]** Feed Cost: 107 (Task: pg_013)
- **[solved_sql]** task_sql::pg_013: question=Em fevereiro de 2026 na fazenda Parousia, qual lote teve a maior média de custo de alimentação? || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_custo_alimentacao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Cost'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY media_custo_alimentacao DESC
LIMIT 1; (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_013: {"planner_ms": 4413.2, "sql_generator_ms": 3380.86, "executor_repair_ms": 121.18} (Task: pg_013)
- **[KPI_ID]** Animais: 103 (Task: pg_014)
- **[FARM_ID]** Parousia: 1 (Task: pg_014)
- **[solved_sql]** task_sql::pg_014: question=Quantos registros mensais entraram no cálculo de animais por lote em janeiro de 2026 na fazenda Parousia? || sql=SELECT l.name AS lote,
       m.date_record AS data_registro,
       COUNT(m.id) AS total_registros
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Animais'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
GROUP BY l.name, m.date_record
ORDER BY m.date_record; (Task: pg_014)
- **[stage_metrics]** task_metrics::pg_014: {"planner_ms": 4653.51, "sql_generator_ms": 5619.77, "executor_repair_ms": 125.28} (Task: pg_014)
- **[LOTE_ID]** Lote C: 19 (Task: pg_015)
- **[LOTE_ID]** Lote E: 20 (Task: pg_015)
- **[KPI_ID]** Consumo: 105 (Task: pg_015)
- **[solved_sql]** task_sql::pg_015: question=Compare o total mensal de consumo médio entre Lote C e Lote E em fevereiro de 2026 na fazenda Parousia. || sql=WITH consumo_medio AS (
  SELECT l.name AS lote,
         DATE_TRUNC('month', m.date_record)::date AS mes,
         SUM(m.value) AS total_consumo_medio
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  JOIN public.lote l ON l.id = m.lote_id
  WHERE f.name = 'Parousia'
    AND k.name_kpi = 'consumo_medio'
    AND l.name IN ('Lote C', 'Lote E')
    AND m.date_record >= DATE '2026-02-01'
    AND m.date_record < DATE '2026-03-01'
  GROUP BY l.name, mes
)
SELECT lote,
       mes,
       total_consumo_medio
FROM consumo_medio
ORDER BY mes; (Task: pg_015)
- **[stage_metrics]** task_metrics::pg_015: {"planner_ms": 4975.85, "sql_generator_ms": 3926.57, "executor_repair_ms": 120.96} (Task: pg_015)
- **[KPI ID]** Producao: 104 (Task: pg_016)
- **[Farm ID]** Parousia: 1 (Task: pg_016)
- **[solved_sql]** task_sql::pg_016: question=Quais foram os 3 maiores registros de produção em fevereiro de 2026 na fazenda Parousia? || sql=SELECT 
    l.name AS lote,
    m.date_record AS data_registro,
    m.value AS valor
FROM 
    public.measure m
JOIN 
    public.farm f ON f.id = m.farm_id
JOIN 
    public.lote l ON l.id = m.lote_id
JOIN 
    public.kpi k ON k.id = m.id_kpi_mea
WHERE 
    f.name = 'Parousia'
    AND k.name_kpi = 'Producao'
    AND m.date_record >= DATE '2026-02-01'
    AND m.date_record < DATE '2026-03-01'
ORDER BY 
    m.value DESC, 
    m.date_record DESC
LIMIT 3; (Task: pg_016)
- **[stage_metrics]** task_metrics::pg_016: {"planner_ms": 4385.89, "sql_generator_ms": 3478.23, "executor_repair_ms": 116.59} (Task: pg_016)
- **[KPI ID]** Feed Cost: 106 (Task: pg_017)
- **[Farm ID]** Parousia: 1 (Task: pg_017)
- **[solved_sql]** task_sql::pg_017: question=Quem liderou o ranking de custo de alimentação em janeiro de 2026 na fazenda Parousia? || sql=SELECT l.name AS lote,
       m.date_record AS data_registro,
       SUM(m.value) AS total_feed_cost
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Cost'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
GROUP BY l.name, m.date_record
ORDER BY total_feed_cost DESC; (Task: pg_017)
- **[stage_metrics]** task_metrics::pg_017: {"planner_ms": 4513.44, "sql_generator_ms": 6204.35, "executor_repair_ms": 114.02} (Task: pg_017)
- **[Farm ID]** Parousia: 1 (Task: pg_018)
- **[KPI ID]** DEL: 104 (Task: pg_018)
- **[solved_sql]** task_sql::pg_018: question=Mostre os 5 maiores valores de DEL em janeiro de 2026 na fazenda Parousia, com lote e dia. || sql=SELECT m.value, m.date_record, l.name AS lote_name
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE k.name_kpi = 'DEL'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
  AND l.name = 'Parousia'
ORDER BY m.value DESC
LIMIT 5; (Task: pg_018)
- **[stage_metrics]** task_metrics::pg_018: {"planner_ms": 3991.3, "sql_generator_ms": 3576.7, "executor_repair_llm_ms": 2877.58, "executor_repair_attempts": 4.0, "executor_repair_ms": 11525.26, "executor_empty_accepted": 1.0} (Task: pg_018)
- **[KPI]** Consumo Médio: consumo_medio (Task: pg_019)
- **[Farm ID]** Fazenda Parousia: 1 (Task: pg_019)
- **[solved_sql]** task_sql::pg_019: question=No mês de fevereiro de 2026, qual lote teve o maior registro de consumo médio na fazenda Parousia? || sql=SELECT m.lote_id, AVG(m.value) AS media_consumo
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'consumo_medio'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY m.lote_id
ORDER BY media_consumo DESC
LIMIT 1; (Task: pg_019)
- **[stage_metrics]** task_metrics::pg_019: {"planner_ms": 4455.55, "sql_generator_ms": 7777.63, "executor_repair_ms": 125.87} (Task: pg_019)
- **[KPI ID]** Producao: 104 (Task: pg_020)
- **[Farm ID]** Parousia: 1 (Task: pg_020)
- **[solved_sql]** task_sql::pg_020: question=Para produção em fevereiro de 2026 na fazenda Parousia, mostre os três primeiros colocados do ranking mensal. || sql=SELECT m.date_record, l.name AS lote, SUM(m.value) AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY m.date_record, l.name
ORDER BY SUM(m.value) DESC, m.date_record DESC
LIMIT 3; (Task: pg_020)
- **[stage_metrics]** task_metrics::pg_020: {"planner_ms": 4941.5, "sql_generator_ms": 3927.83, "executor_repair_llm_ms": 3308.75, "executor_repair_attempts": 2.0, "executor_repair_ms": 103.26} (Task: pg_020)
- **[Farm ID]** Parousia: 1 (Task: pg_021)
- **[KPI ID]** Producao: 104 (Task: pg_021)
- **[solved_sql]** task_sql::pg_021: question=Qual foi a média da nota de qualidade da produção por lote na fazenda Parousia em fevereiro de 2026? || sql=SELECT * FROM measure LIMIT 5; (Task: pg_021)
- **[stage_metrics]** task_metrics::pg_021: {"planner_ms": 4727.11, "sql_generator_ms": 5673.57, "executor_repair_ms": 112.42} (Task: pg_021)
- **[stage_metrics]** task_metrics::pg_022: {"planner_ms": 3514.16, "sql_generator_ms": 5949.12, "executor_repair_llm_ms": 3526.52, "executor_repair_attempts": 2.0, "executor_repair_ms": 67.12} (Task: pg_022)
- **[Farm ID]** Parousia: 1 (Task: pg_023)
- **[KPI]** Consumo: consumo_medio (Task: pg_023)
- **[solved_sql]** task_sql::pg_023: question=Mostre os 10 registros mais recentes de consumo com menor nota de qualidade na fazenda Parousia. || sql=SELECT
  l.name AS lote,
  m.date_record AS data,
  m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Consumo'
ORDER BY m.date_record DESC
LIMIT 10; (Task: pg_023)
- **[stage_metrics]** task_metrics::pg_023: {"planner_ms": 3598.19, "sql_generator_ms": 4570.26, "executor_repair_ms": 116.12} (Task: pg_023)
- **[KPI ID]** Producao: 104 (Task: pg_024)
- **[KPI ID]** DEL: 107 (Task: pg_024)
- **[Farm ID]** Parousia: 1 (Task: pg_024)
- **[Lote ID]** Lote A: 17 (Task: pg_024)
- **[solved_sql]** task_sql::pg_024: question=No Lote A da fazenda Parousia, compare a média da nota de qualidade entre produção e DEL. || sql=SELECT * FROM measure LIMIT 5; (Task: pg_024)
- **[stage_metrics]** task_metrics::pg_024: {"planner_ms": 4263.14, "sql_generator_ms": 6254.67, "executor_repair_ms": 121.76} (Task: pg_024)
- **[Lote ID]** Lote A: 17 (Task: pg_025)
- **[Farm ID]** Parousia: 1 (Task: pg_025)
- **[solved_sql]** task_sql::pg_025: question=Qual é o registro mais recente de consumo médio por lote na fazenda Parousia, trazendo dia, valor e nota de qualidade? || sql=SELECT DISTINCT ON (l.id)
    l.name AS lote,
    m.date_record AS dia,
    m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND m.id_kpi_mea = 113
ORDER BY l.id, m.date_record DESC; (Task: pg_025)
- **[stage_metrics]** task_metrics::pg_025: {"planner_ms": 3793.21, "sql_generator_ms": 7798.19, "executor_repair_ms": 109.48} (Task: pg_025)
- **[lote_id]** Lote A: 17 (Task: pg_026)
- **[farm_id]** Parousia: 1 (Task: pg_026)
- **[solved_sql]** task_sql::pg_026: question=Quais são os valores mais recentes de cada indicador complementar disponível? || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS valor,
  m.date_record AS data
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
ORDER BY l.id, m.date_record DESC; (Task: pg_026)
- **[stage_metrics]** task_metrics::pg_026: {"planner_ms": 3811.88, "sql_generator_ms": 3954.82, "executor_repair_ms": 126.18} (Task: pg_026)
- **[solved_sql]** task_sql::pg_027: question=Qual indicador complementar teve o maior valor na data mais recente disponível para ele? || sql=SELECT
  d.atributo AS indicador,
  d.data_ref AS data,
  d.value AS valor
FROM public.dado_complementar d
WHERE (d.atributo, d.data_ref) IN (
  SELECT atributo, MAX(data_ref)
  FROM public.dado_complementar
  GROUP BY atributo
)
ORDER BY d.value DESC, d.atributo
LIMIT 1; (Task: pg_027)
- **[stage_metrics]** task_metrics::pg_027: {"planner_ms": 2522.05, "sql_generator_ms": 4962.8, "executor_repair_llm_ms": 2764.44, "executor_repair_attempts": 2.0, "executor_repair_ms": 113.8} (Task: pg_027)
- **[lote_id]** Lote A: 17 (Task: pg_028)
- **[lote_id]** Lote B: 18 (Task: pg_028)
- **[lote_id]** Lote C: 19 (Task: pg_028)
- **[solved_sql]** task_sql::pg_028: question=Para cada indicador complementar, mostre a diferença entre o valor mais recente e o valor imediatamente anterior. || sql=WITH historico AS (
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
ORDER BY h.atributo; (Task: pg_028)
- **[stage_metrics]** task_metrics::pg_028: {"planner_ms": 3364.35, "sql_generator_ms": 5469.64, "executor_repair_ms": 116.0} (Task: pg_028)
- **[solved_sql]** task_sql::pg_029: question=Quais indicadores complementares têm valor mais recente acima da média histórica do próprio indicador? || sql=WITH avg_values AS (
  SELECT 
    id_kpi_mea,
    AVG(value) AS avg_value
  FROM measure
  GROUP BY id_kpi_mea
)
SELECT 
  k.name_kpi, 
  l.name AS lote_name, 
  m.date_record, 
  m.value
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
JOIN avg_values av ON av.id_kpi_mea = m.id_kpi_mea
WHERE m.value > av.avg_value
ORDER BY m.date_record DESC; (Task: pg_029)
- **[stage_metrics]** task_metrics::pg_029: {"planner_ms": 3576.96, "sql_generator_ms": 4788.53, "executor_repair_ms": 120.46} (Task: pg_029)
- **[lote_id]** Lote A: 17 (Task: pg_030)
- **[lote_id]** Lote B: 18 (Task: pg_030)
- **[lote_id]** Lote C: 19 (Task: pg_030)
- **[solved_sql]** task_sql::pg_030: question=No histórico complementar, quais foram os três maiores registros já observados, com indicador, data e valor? || sql=SELECT
  d.atributo AS indicador,
  d.data_ref AS data,
  d.value AS valor
FROM public.dado_complementar d
ORDER BY d.value DESC, d.data_ref DESC
LIMIT 3; (Task: pg_030)
- **[stage_metrics]** task_metrics::pg_030: {"planner_ms": 2342.57, "sql_generator_ms": 3139.41, "executor_repair_ms": 108.39} (Task: pg_030)
- **[KPI ID]** Producao: 104 (Task: pg_001)
- **[Farm ID]** Parousia: 1 (Task: pg_001)
- **[Lote ID]** Lote A: 17 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Quais foram os valores de produção do Lote A da fazenda Parousia entre 1 e 7 de janeiro de 2026, mostrando dia e valor? || sql=SELECT m.date_record AS dia, m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote A'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-01-08'; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 4090.65, "sql_generator_ms": 4797.13, "executor_repair_ms": 119.37} (Task: pg_001)
- **[Lote ID]** Lote C: 19 (Task: pg_002)
- **[Farm ID]** Parousia: 1 (Task: pg_002)
- **[solved_sql]** task_sql::pg_002: question=Mostre os registros de consumo do Lote C da fazenda Parousia no mês de fevereiro de 2026, com dia e valor. || sql=SELECT 
  m.date_record AS data,
  m.value AS valor
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE l.name = 'Lote C'
  AND k.name_kpi = 'Consumo'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_002)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 4061.35, "sql_generator_ms": 2863.86, "executor_repair_ms": 120.22} (Task: pg_002)
- **[Farm ID]** Parousia: 1 (Task: pg_003)
- **[Lote ID]** Lote E: 20 (Task: pg_003)
- **[solved_sql]** task_sql::pg_003: question=Qual foi o maior valor diário de receita do leite no Lote E da fazenda Parousia em fevereiro de 2026? || sql=SELECT MAX(m.value) AS valor_maximo
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote E'
  AND k.name_kpi = 'Receita do Leite'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_003)
- **[stage_metrics]** task_metrics::pg_003: {"planner_ms": 4167.08, "sql_generator_ms": 6080.17, "executor_repair_ms": 105.98} (Task: pg_003)
- **[KPI ID]** preco_leite: 106 (Task: pg_004)
- **[Farm ID]** Parousia: 1 (Task: pg_004)
- **[Lote ID]** Lote B: 18 (Task: pg_004)
- **[solved_sql]** task_sql::pg_004: question=Liste os dias em que o preço do leite ficou acima de 2,0 no Lote B da fazenda Parousia em janeiro de 2026. || sql=SELECT m.date_record, f.name AS farm_name, l.name AS lote_name, k.name_kpi, m.value
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote B'
  AND k.name_kpi = 'Preço do Leite'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
  AND m.value > 2.0
LIMIT 5; (Task: pg_004)
- **[stage_metrics]** task_metrics::pg_004: {"planner_ms": 4149.58, "sql_generator_ms": 8941.38, "executor_repair_llm_ms": 3151.73, "executor_repair_attempts": 4.0, "executor_repair_ms": 12775.12, "executor_empty_accepted": 1.0} (Task: pg_004)
- **[Lote ID]** Lote A: 17 (Task: pg_005)
- **[Lote ID]** Lote B: 18 (Task: pg_005)
- **[Lote ID]** Lote C: 19 (Task: pg_005)
- **[Lote ID]** Lote E: 20 (Task: pg_005)
- **[solved_sql]** task_sql::pg_005: question=Entre os lotes A, B, C e E da fazenda Parousia, qual teve o maior valor de produção em todo fevereiro de 2026? || sql=SELECT 
    l.name AS lote,
    m.date_record AS data_registro,
    m.value AS valor
FROM 
    public.measure m
JOIN 
    public.farm f ON f.id = m.farm_id
JOIN 
    public.kpi k ON k.id = m.id_kpi_mea
JOIN 
    public.lote l ON l.id = m.lote_id
WHERE 
    f.name = 'Parousia'
    AND k.name_kpi = 'Producao'
    AND m.date_record >= DATE '2026-02-01'
    AND m.date_record < DATE '2026-03-01'
    AND l.name IN ('Lote A', 'Lote B', 'Lote C', 'Lote E')
GROUP BY 
    l.name, m.date_record, m.value
ORDER BY 
    SUM(m.value) DESC, m.date_record DESC
LIMIT 1; (Task: pg_005)
- **[stage_metrics]** task_metrics::pg_005: {"planner_ms": 4464.55, "sql_generator_ms": 7049.92, "executor_repair_ms": 117.95} (Task: pg_005)
- **[KPI ID]** Producao: 104 (Task: pg_006)
- **[Farm ID]** Parousia: 1 (Task: pg_006)
- **[solved_sql]** task_sql::pg_006: question=Qual é o valor mais recente de produção de cada lote da fazenda Parousia? || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS valor,
  m.date_record AS data
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
ORDER BY l.id, m.date_record DESC; (Task: pg_006)
- **[stage_metrics]** task_metrics::pg_006: {"planner_ms": 3531.68, "sql_generator_ms": 4625.71, "executor_repair_ms": 115.47} (Task: pg_006)
- **[KPI ID]** Consumo: 105 (Task: pg_007)
- **[Farm ID]** Parousia: 1 (Task: pg_007)
- **[Lote ID]** Lote A: 17 (Task: pg_007)
- **[Lote ID]** Lote C: 19 (Task: pg_007)
- **[Lote ID]** Lote E: 21 (Task: pg_007)
- **[solved_sql]** task_sql::pg_007: question=Qual foi o último valor de consumo registrado nos lotes A, C e E da fazenda Parousia? || sql=SELECT m.date_record, m.value, l.name AS lote
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Consumo'
  AND l.name IN ('Lote A', 'Lote C', 'Lote E')
ORDER BY l.id, m.date_record DESC
LIMIT 5; (Task: pg_007)
- **[stage_metrics]** task_metrics::pg_007: {"planner_ms": 4192.42, "sql_generator_ms": 6337.86, "executor_repair_ms": 113.88} (Task: pg_007)
- **[Farm ID]** Parousia: 1 (Task: pg_008)
- **[solved_sql]** task_sql::pg_008: question=No cenário mais recente da fazenda Parousia, quais lotes estão com valor zero para algum indicador? || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.date_record AS data_registro,
  m.value AS valor
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
WHERE l.name = 'Parousia'
  AND m.value = 0
ORDER BY l.id, m.date_record DESC; (Task: pg_008)
- **[stage_metrics]** task_metrics::pg_008: {"planner_ms": 3365.28, "sql_generator_ms": 2950.18, "executor_repair_llm_ms": 2868.92, "executor_repair_attempts": 4.0, "executor_repair_ms": 11720.81, "executor_empty_accepted": 1.0} (Task: pg_008)
- **[Farm ID]** Parousia: 1 (Task: pg_009)
- **[KPI ID]** preco_leite: 106 (Task: pg_009)
- **[solved_sql]** task_sql::pg_009: question=Entre os lotes da fazenda Parousia, qual possui o maior valor mais recente de preço do leite? || sql=WITH latest_per_lote AS (
  SELECT DISTINCT ON (l.id)
    l.name AS lote,
    m.date_record AS data_registro,
    m.value AS valor
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.lote l ON l.id = m.lote_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  WHERE f.name = 'Parousia'
    AND k.name_kpi = 'preco_leite'
  ORDER BY l.id, m.date_record DESC
)
SELECT
  x.lote,
  x.data_registro,
  x.valor
FROM latest_per_lote x
ORDER BY x.valor DESC, x.data_registro DESC
LIMIT 1; (Task: pg_009)
- **[stage_metrics]** task_metrics::pg_009: {"planner_ms": 3732.97, "sql_generator_ms": 3391.56, "executor_repair_ms": 109.24} (Task: pg_009)
- **[Lote ID]** Lote A: 17 (Task: pg_010)
- **[Farm ID]** Parousia: 1 (Task: pg_010)
- **[solved_sql]** task_sql::pg_010: question=Mostre o último valor de gordura e proteína do Lote A da fazenda Parousia. || sql=WITH gordura AS (
  SELECT DISTINCT ON (l.id)
    m.value AS gordura,
    m.date_record AS data_gordura,
    l.name AS lote
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  JOIN public.lote l ON l.id = m.lote_id
  WHERE f.name = 'Parousia'
    AND l.name = 'Lote A'
    AND k.name_kpi = 'fat'
  ORDER BY l.id, m.date_record DESC
),
proteína AS (
  SELECT DISTINCT ON (l.id)
    m.value AS proteína,
    m.date_record AS data_proteína,
    l.name AS lote
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  JOIN public.lote l ON l.id = m.lote_id
  WHERE f.name = 'Parousia'
    AND l.name = 'Lote A'
    AND k.name_kpi = 'pro'
  ORDER BY l.id, m.date_record DESC
)
SELECT g.gordura, g.data_gordura, p.proteína, p.data_proteína
FROM gordura g
JOIN proteína p ON g.lote = p.lote; (Task: pg_010)
- **[stage_metrics]** task_metrics::pg_010: {"planner_ms": 3763.45, "sql_generator_ms": 6530.74, "executor_repair_llm_ms": 4360.45, "executor_repair_attempts": 2.0, "executor_repair_ms": 8830.96} (Task: pg_010)
- **[KPI ID]** Producao: 104 (Task: pg_011)
- **[Farm ID]** Parousia: 1 (Task: pg_011)
- **[solved_sql]** task_sql::pg_011: question=Qual foi o total mensal de produção por lote da fazenda Parousia em janeiro e fevereiro de 2026? || sql=SELECT 
    l.name AS lote,
    DATE_TRUNC('month', m.date_record)::date AS mes,
    SUM(m.value) AS total_producao
FROM 
    public.measure m
JOIN 
    public.farm f ON f.id = m.farm_id
JOIN 
    public.lote l ON l.id = m.lote_id
JOIN 
    public.kpi k ON k.id = m.id_kpi_mea
WHERE 
    f.name = 'Parousia'
    AND k.name_kpi = 'Producao'
    AND m.date_record >= DATE '2026-01-01'
    AND m.date_record < DATE '2027-01-01'
GROUP BY 
    l.name, mes
ORDER BY 
    mes; (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_011: {"planner_ms": 4804.96, "sql_generator_ms": 3391.9, "executor_repair_ms": 113.49} (Task: pg_011)
- **[Lote ID]** Lote B: 18 (Task: pg_012)
- **[Farm ID]** Parousia: 1 (Task: pg_012)
- **[solved_sql]** task_sql::pg_012: question=Como ficou a média mensal de consumo do Lote B da fazenda Parousia em janeiro e fevereiro de 2026? || sql=SELECT DATE_TRUNC('month', m.date_record)::date AS mes,
       AVG(m.value) AS media_consumo
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote B'
  AND k.name_kpi = 'Consumo'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'
GROUP BY mes
ORDER BY mes; (Task: pg_012)
- **[stage_metrics]** task_metrics::pg_012: {"planner_ms": 4592.63, "sql_generator_ms": 3177.85, "executor_repair_ms": 110.77} (Task: pg_012)
- **[Farm ID]** Parousia: 1 (Task: pg_013)
- **[Lote ID]** Lote A: 17 (Task: pg_013)
- **[Lote ID]** Lote B: 18 (Task: pg_013)
- **[Lote ID]** Lote C: 19 (Task: pg_013)
- **[solved_sql]** task_sql::pg_013: question=Em fevereiro de 2026 na fazenda Parousia, qual lote teve a maior média de custo de alimentação? || sql=SELECT m.value, f.name AS farm_name, k.name_kpi, l.name AS lote_name, m.date_record
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Cost'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
LIMIT 5; (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_013: {"planner_ms": 4380.3, "sql_generator_ms": 5542.44, "executor_repair_ms": 116.84} (Task: pg_013)
- **[KPI ID]** Animais: 103 (Task: pg_014)
- **[Farm ID]** Parousia: 1 (Task: pg_014)
- **[solved_sql]** task_sql::pg_014: question=Quantos registros mensais entraram no cálculo de animais por lote em janeiro de 2026 na fazenda Parousia? || sql=SELECT l.name AS lote,
       m.date_record AS data_registro,
       m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Animais'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
ORDER BY l.name, m.date_record; (Task: pg_014)
- **[stage_metrics]** task_metrics::pg_014: {"planner_ms": 4290.08, "sql_generator_ms": 5282.28, "executor_repair_ms": 112.96} (Task: pg_014)
- **[Lote ID]** Lote C: 19 (Task: pg_015)
- **[Lote ID]** Lote E: 20 (Task: pg_015)
- **[solved_sql]** task_sql::pg_015: question=Compare o total mensal de consumo médio entre Lote C e Lote E em fevereiro de 2026 na fazenda Parousia. || sql=SELECT l.name AS lote,
       DATE_TRUNC('month', m.date_record)::date AS mes,
       SUM(m.value) AS total_consumo_medio
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'consumo_medio'
  AND l.name IN ('Lote C', 'Lote E')
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name, mes
ORDER BY mes; (Task: pg_015)
- **[stage_metrics]** task_metrics::pg_015: {"planner_ms": 4758.53, "sql_generator_ms": 3401.32, "executor_repair_ms": 116.0} (Task: pg_015)
- **[KPI ID]** Producao: 104 (Task: pg_016)
- **[Farm ID]** Parousia: 1 (Task: pg_016)
- **[solved_sql]** task_sql::pg_016: question=Quais foram os 3 maiores registros de produção em fevereiro de 2026 na fazenda Parousia? || sql=SELECT 
    l.name AS lote,
    m.date_record AS data_registro,
    m.value AS valor
FROM 
    public.measure m
JOIN 
    public.farm f ON f.id = m.farm_id
JOIN 
    public.lote l ON l.id = m.lote_id
JOIN 
    public.kpi k ON k.id = m.id_kpi_mea
WHERE 
    f.name = 'Parousia'
    AND k.name_kpi = 'Producao'
    AND m.date_record >= DATE '2026-02-01'
    AND m.date_record < DATE '2026-03-01'
ORDER BY 
    m.value DESC, 
    m.date_record DESC
LIMIT 3; (Task: pg_016)
- **[stage_metrics]** task_metrics::pg_016: {"planner_ms": 4040.41, "sql_generator_ms": 3239.7, "executor_repair_ms": 118.8} (Task: pg_016)
- **[KPI ID]** Feed Cost: 106 (Task: pg_017)
- **[Farm ID]** Parousia: 1 (Task: pg_017)
- **[solved_sql]** task_sql::pg_017: question=Quem liderou o ranking de custo de alimentação em janeiro de 2026 na fazenda Parousia? || sql=SELECT l.name AS lote,
       m.date_record AS data_registro,
       SUM(m.value) AS total_feed_cost
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Cost'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
GROUP BY l.name, m.date_record
ORDER BY total_feed_cost DESC; (Task: pg_017)
- **[stage_metrics]** task_metrics::pg_017: {"planner_ms": 4182.79, "sql_generator_ms": 5613.2, "executor_repair_ms": 126.79} (Task: pg_017)
- **[KPI ID]** DEL: 104 (Task: pg_018)
- **[Farm ID]** Parousia: 1 (Task: pg_018)
- **[solved_sql]** task_sql::pg_018: question=Mostre os 5 maiores valores de DEL em janeiro de 2026 na fazenda Parousia, com lote e dia. || sql=SELECT l.name AS lote,
       m.date_record AS data_registro,
       m.value AS valor
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'DEL'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
ORDER BY m.value DESC
LIMIT 5; (Task: pg_018)
- **[stage_metrics]** task_metrics::pg_018: {"planner_ms": 3846.1, "sql_generator_ms": 2855.56, "executor_repair_ms": 108.6} (Task: pg_018)
- **[lote_id]** Lote A: 17 (Task: pg_019)
- **[farm_id]** Parousia: 1 (Task: pg_019)
- **[solved_sql]** task_sql::pg_019: question=No mês de fevereiro de 2026, qual lote teve o maior registro de consumo médio na fazenda Parousia? || sql=SELECT l.name AS lote,
       m.date_record AS data_registro,
       AVG(m.value) AS media_consumo
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'consumo_medio'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name, m.date_record
ORDER BY media_consumo DESC
LIMIT 1; (Task: pg_019)
- **[stage_metrics]** task_metrics::pg_019: {"planner_ms": 4264.78, "sql_generator_ms": 3148.27, "executor_repair_llm_ms": 2968.26, "executor_repair_attempts": 1.0, "executor_repair_ms": 3148.55} (Task: pg_019)
- **[kpi_id]** Producao: 104 (Task: pg_020)
- **[farm_id]** Parousia: 1 (Task: pg_020)
- **[solved_sql]** task_sql::pg_020: question=Para produção em fevereiro de 2026 na fazenda Parousia, mostre os três primeiros colocados do ranking mensal. || sql=SELECT m.date_record, l.name AS lote_name, SUM(m.value) AS total_production
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY m.date_record, l.name
ORDER BY total_production DESC, m.date_record DESC
LIMIT 3; (Task: pg_020)
- **[stage_metrics]** task_metrics::pg_020: {"planner_ms": 4718.02, "sql_generator_ms": 8361.28, "executor_repair_ms": 110.68} (Task: pg_020)
- **[farm_id]** Parousia: 1 (Task: pg_021)
- **[kpi_id]** Producao: 104 (Task: pg_021)
- **[solved_sql]** task_sql::pg_021: question=Qual foi a média da nota de qualidade da produção por lote na fazenda Parousia em fevereiro de 2026? || sql=SELECT
  l.name AS lote,
  AVG(m.value) AS media_nota_qualidade
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_021)
- **[stage_metrics]** task_metrics::pg_021: {"planner_ms": 4403.52, "sql_generator_ms": 3114.39, "executor_repair_ms": 110.82} (Task: pg_021)
- **[Farm ID]** Parousia: 1 (Task: pg_022)
- **[KPI ID]** Feed Cost: 106 (Task: pg_022)
- **[solved_sql]** task_sql::pg_022: question=Quantas ocorrências marcadas como recomposição de histórico existem por lote para custo de alimentação na fazenda Parousia? || sql=WITH latest_events AS (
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
  WHERE f.name = 'Parousia'
    AND k.name_kpi = 'Feed Cost'
)
SELECT
  b.lote,
  COUNT(*) AS quantidade
FROM base b
WHERE b.is_backfill = true
GROUP BY b.lote
ORDER BY b.lote; (Task: pg_022)
- **[stage_metrics]** task_metrics::pg_022: {"planner_ms": 3418.48, "sql_generator_ms": 5389.62, "executor_repair_ms": 118.13} (Task: pg_022)
- **[KPI ID]** Consumo: 105 (Task: pg_023)
- **[Farm ID]** Parousia: 1 (Task: pg_023)
- **[solved_sql]** task_sql::pg_023: question=Mostre os 10 registros mais recentes de consumo com menor nota de qualidade na fazenda Parousia. || sql=SELECT
  l.name AS lote,
  m.date_record AS data,
  m.value AS valor
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'Consumo'
ORDER BY m.date_record DESC, m.value ASC
LIMIT 10; (Task: pg_023)
- **[stage_metrics]** task_metrics::pg_023: {"planner_ms": 3306.65, "sql_generator_ms": 4723.69, "executor_repair_llm_ms": 2722.18, "executor_repair_attempts": 2.0, "executor_repair_ms": 108.49} (Task: pg_023)
- **[Lote ID]** Lote A: 17 (Task: pg_024)
- **[Farm ID]** Parousia: 1 (Task: pg_024)
- **[solved_sql]** task_sql::pg_024: question=No Lote A da fazenda Parousia, compare a média da nota de qualidade entre produção e DEL. || sql=SELECT
  k.name_kpi AS indicador,
  AVG(m.value) AS media_nota_qualidade
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote A'
  AND k.name_kpi IN ('Producao', 'DEL')
GROUP BY k.name_kpi
ORDER BY k.name_kpi; (Task: pg_024)
- **[stage_metrics]** task_metrics::pg_024: {"planner_ms": 4135.7, "sql_generator_ms": 7570.54, "executor_repair_ms": 122.74} (Task: pg_024)
- **[Farm ID]** Parousia: 1 (Task: pg_025)
- **[Lote ID]** Lote A: 17 (Task: pg_025)
- **[KPI ID]** Consumo Médio: 105 (Task: pg_025)
- **[solved_sql]** task_sql::pg_025: question=Qual é o registro mais recente de consumo médio por lote na fazenda Parousia, trazendo dia, valor e nota de qualidade? || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.date_record AS dia,
  m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
ORDER BY l.id, m.date_record DESC; (Task: pg_025)
- **[stage_metrics]** task_metrics::pg_025: {"planner_ms": 3597.07, "sql_generator_ms": 8666.85, "executor_repair_ms": 106.68} (Task: pg_025)
- **[solved_sql]** task_sql::pg_026: question=Quais são os valores mais recentes de cada indicador complementar disponível? || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS valor,
  m.date_record AS data
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
ORDER BY l.id, m.date_record DESC; (Task: pg_026)
- **[stage_metrics]** task_metrics::pg_026: {"planner_ms": 3010.32, "sql_generator_ms": 3698.1, "executor_repair_ms": 124.31} (Task: pg_026)
- **[solved_sql]** task_sql::pg_027: question=Qual indicador complementar teve o maior valor na data mais recente disponível para ele? || sql=SELECT
  d.atributo AS indicador,
  d.data_ref AS data,
  d.value AS valor
FROM public.dado_complementar d
JOIN (
  SELECT atributo, MAX(data_ref) AS max_data_ref
  FROM public.dado_complementar
  GROUP BY atributo
) latest ON d.atributo = latest.atributo AND d.data_ref = latest.max_data_ref
ORDER BY d.value DESC, d.atributo
LIMIT 1; (Task: pg_027)
- **[stage_metrics]** task_metrics::pg_027: {"planner_ms": 2466.03, "sql_generator_ms": 4515.95, "executor_repair_ms": 123.7} (Task: pg_027)
- **[lote_id]** Lote A: 17 (Task: pg_028)
- **[lote_id]** Lote B: 18 (Task: pg_028)
- **[lote_id]** Lote C: 19 (Task: pg_028)
- **[solved_sql]** task_sql::pg_028: question=Para cada indicador complementar, mostre a diferença entre o valor mais recente e o valor imediatamente anterior. || sql=SELECT * FROM dado_complementar LIMIT 5; (Task: pg_028)
- **[stage_metrics]** task_metrics::pg_028: {"planner_ms": 3726.8, "sql_generator_ms": 2631.27, "executor_repair_ms": 120.44} (Task: pg_028)
- **[lote_id]** Lote A: 17 (Task: pg_029)
- **[lote_id]** Lote B: 18 (Task: pg_029)
- **[lote_id]** Lote C: 19 (Task: pg_029)
- **[solved_sql]** task_sql::pg_029: question=Quais indicadores complementares têm valor mais recente acima da média histórica do próprio indicador? || sql=SELECT DISTINCT ON (m.lote_id)
  l.name AS lote,
  m.date_record AS data,
  m.value AS valor,
  k.name_kpi AS indicador
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE m.value > (
  SELECT AVG(m2.value)
  FROM measure m2
  WHERE m2.id_kpi_mea = m.id_kpi_mea
)
ORDER BY m.lote_id, m.date_record DESC; (Task: pg_029)
- **[stage_metrics]** task_metrics::pg_029: {"planner_ms": 3573.69, "sql_generator_ms": 5585.39, "executor_repair_llm_ms": 3483.07, "executor_repair_attempts": 2.0, "executor_repair_ms": 480.23} (Task: pg_029)
- **[lote_id]** Lote A: 17 (Task: pg_030)
- **[lote_id]** Lote B: 18 (Task: pg_030)
- **[lote_id]** Lote C: 19 (Task: pg_030)
- **[solved_sql]** task_sql::pg_030: question=No histórico complementar, quais foram os três maiores registros já observados, com indicador, data e valor? || sql=SELECT
  d.atributo AS indicador,
  d.data_ref AS data,
  d.value AS valor
FROM public.dado_complementar d
ORDER BY d.value DESC, d.data_ref DESC
LIMIT 3; (Task: pg_030)
- **[stage_metrics]** task_metrics::pg_030: {"planner_ms": 2567.45, "sql_generator_ms": 3185.82, "executor_repair_ms": 117.51} (Task: pg_030)
- **[lote_id]** Lote A: 17 (Task: pg_001)
- **[farm_id]** Parousia: 1 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Quais foram os valores de produção do Lote A da fazenda Parousia entre 1 e 7 de janeiro de 2026, mostrando dia e valor? || sql=SELECT m.date_record AS dia, m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote A'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-01-08'; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 4041.49, "sql_generator_ms": 4798.21, "executor_repair_ms": 113.14} (Task: pg_001)
- **[id_kpi_mea]** Consumo: 105 (Task: pg_002)
- **[farm_id]** Parousia: 1 (Task: pg_002)
- **[lote_id]** Lote C: 19 (Task: pg_002)
- **[solved_sql]** task_sql::pg_002: question=Mostre os registros de consumo do Lote C da fazenda Parousia no mês de fevereiro de 2026, com dia e valor. || sql=SELECT 
  m.date_record AS data,
  m.value AS valor
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE l.name = 'Lote C'
  AND k.name_kpi = 'Consumo'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_002)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 4072.64, "sql_generator_ms": 2870.5, "executor_repair_ms": 117.47} (Task: pg_002)
- **[lote_id]** Lote E: 19 (Task: pg_003)
- **[farm_id]** Parousia: 1 (Task: pg_003)
- **[solved_sql]** task_sql::pg_003: question=Qual foi o maior valor diário de receita do leite no Lote E da fazenda Parousia em fevereiro de 2026? || sql=SELECT m.value
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Receita do Leite'
  AND l.name = 'Lote E'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
ORDER BY m.value DESC
LIMIT 1; (Task: pg_003)
- **[stage_metrics]** task_metrics::pg_003: {"planner_ms": 4168.46, "sql_generator_ms": 4923.45, "executor_repair_ms": 109.01} (Task: pg_003)
- **[farm_id]** Parousia: 1 (Task: pg_004)
- **[lote_id]** Lote B: 18 (Task: pg_004)
- **[solved_sql]** task_sql::pg_004: question=Liste os dias em que o preço do leite ficou acima de 2,0 no Lote B da fazenda Parousia em janeiro de 2026. || sql=SELECT m.date_record AS data_registro,
       l.name AS lote,
       SUM(m.value) AS total_feed_cost
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name IN ('Lote B', 'Lote C')
  AND k.name_kpi = 'Total Feed Cost'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
GROUP BY m.date_record, l.name
ORDER BY m.date_record; (Task: pg_004)
- **[stage_metrics]** task_metrics::pg_004: {"planner_ms": 4092.22, "sql_generator_ms": 5300.01, "executor_repair_llm_ms": 3066.55, "executor_repair_attempts": 1.0, "executor_repair_ms": 3312.95} (Task: pg_004)
- **[farm_id]** Parousia: 1 (Task: pg_005)
- **[lote_id]** Lote A: 17 (Task: pg_005)
- **[lote_id]** Lote B: 18 (Task: pg_005)
- **[lote_id]** Lote C: 19 (Task: pg_005)
- **[lote_id]** Lote E: 21 (Task: pg_005)
- **[solved_sql]** task_sql::pg_005: question=Entre os lotes A, B, C e E da fazenda Parousia, qual teve o maior valor de produção em todo fevereiro de 2026? || sql=WITH latest_per_lote AS (
    SELECT DISTINCT ON (l.id)
        l.name AS lote,
        m.date_record AS data_registro,
        m.value AS valor
    FROM 
        public.measure m
    JOIN 
        public.farm f ON f.id = m.farm_id
    JOIN 
        public.kpi k ON k.id = m.id_kpi_mea
    JOIN 
        public.lote l ON l.id = m.lote_id
    WHERE 
        f.name = 'Parousia'
        AND k.name_kpi = 'Producao'
        AND m.date_record >= DATE '2026-02-01'
        AND m.date_record < DATE '2026-03-01'
        AND l.name IN ('Lote A', 'Lote B', 'Lote C', 'Lote E')
    ORDER BY 
        l.id, m.date_record DESC
)
SELECT 
    x.lote,
    x.data_registro,
    x.valor
FROM 
    latest_per_lote x
ORDER BY 
    x.valor DESC, x.data_registro DESC
LIMIT 1; (Task: pg_005)
- **[stage_metrics]** task_metrics::pg_005: {"planner_ms": 4416.87, "sql_generator_ms": 7155.8, "executor_repair_ms": 175.25} (Task: pg_005)
- **[KPI ID]** Producao: 104 (Task: pg_006)
- **[Farm ID]** Parousia: 1 (Task: pg_006)
- **[solved_sql]** task_sql::pg_006: question=Qual é o valor mais recente de produção de cada lote da fazenda Parousia? || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS valor,
  m.date_record AS data
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
ORDER BY l.id, m.date_record DESC; (Task: pg_006)
- **[stage_metrics]** task_metrics::pg_006: {"planner_ms": 3420.0, "sql_generator_ms": 5065.27, "executor_repair_ms": 112.91} (Task: pg_006)
- **[KPI ID]** Consumo: 105 (Task: pg_007)
- **[Farm ID]** Parousia: 1 (Task: pg_007)
- **[Lote ID]** Lote A: 17 (Task: pg_007)
- **[Lote ID]** Lote C: 19 (Task: pg_007)
- **[Lote ID]** Lote E: 21 (Task: pg_007)
- **[solved_sql]** task_sql::pg_007: question=Qual foi o último valor de consumo registrado nos lotes A, C e E da fazenda Parousia? || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.date_record AS data,
  m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Consumo'
  AND l.name IN ('Lote A', 'Lote C', 'Lote E')
ORDER BY l.id, m.date_record DESC; (Task: pg_007)
- **[stage_metrics]** task_metrics::pg_007: {"planner_ms": 4251.04, "sql_generator_ms": 3049.95, "executor_repair_ms": 114.34} (Task: pg_007)
- **[Farm ID]** Parousia: 1 (Task: pg_008)
- **[solved_sql]** task_sql::pg_008: question=No cenário mais recente da fazenda Parousia, quais lotes estão com valor zero para algum indicador? || sql=WITH latest_per_lote AS (
  SELECT DISTINCT ON (l.id)
    l.name AS lote,
    m.date_record AS data_registro,
    m.value AS valor
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.lote l ON l.id = m.lote_id
  WHERE f.name = 'Parousia'
    AND m.value = 0
  ORDER BY l.id, m.date_record DESC
)
SELECT
  x.lote,
  x.data_registro,
  x.valor
FROM latest_per_lote x
ORDER BY x.data_registro DESC; (Task: pg_008)
- **[stage_metrics]** task_metrics::pg_008: {"planner_ms": 3295.86, "sql_generator_ms": 3021.33, "executor_repair_ms": 115.51} (Task: pg_008)
- **[Farm ID]** Parousia: 1 (Task: pg_009)
- **[solved_sql]** task_sql::pg_009: question=Entre os lotes da fazenda Parousia, qual possui o maior valor mais recente de preço do leite? || sql=WITH latest_per_lote AS (
  SELECT DISTINCT ON (l.id)
    l.name AS lote,
    m.date_record AS data_registro,
    m.value AS valor
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.lote l ON l.id = m.lote_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  WHERE f.name = 'Parousia'
    AND k.name_kpi = 'preco_leite'
  ORDER BY l.id, m.date_record DESC
)
SELECT
  x.lote,
  x.data_registro,
  x.valor
FROM latest_per_lote x
ORDER BY x.valor DESC, x.data_registro DESC
LIMIT 1; (Task: pg_009)
- **[stage_metrics]** task_metrics::pg_009: {"planner_ms": 3696.49, "sql_generator_ms": 3356.94, "executor_repair_ms": 121.16} (Task: pg_009)
- **[Lote ID]** Lote A: 17 (Task: pg_010)
- **[Farm ID]** Parousia: 1 (Task: pg_010)
- **[solved_sql]** task_sql::pg_010: question=Mostre o último valor de gordura e proteína do Lote A da fazenda Parousia. || sql=SELECT DISTINCT ON (m.lote_id)
  m.value AS valor,
  m.date_record AS data
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote A'
  AND k.name_kpi IN ('fat', 'pro')
ORDER BY m.lote_id, m.date_record DESC; (Task: pg_010)
- **[stage_metrics]** task_metrics::pg_010: {"planner_ms": 3770.97, "sql_generator_ms": 2949.94, "executor_repair_ms": 98.96} (Task: pg_010)
- **[KPI ID]** Producao: 104 (Task: pg_011)
- **[Farm ID]** Parousia: 1 (Task: pg_011)
- **[solved_sql]** task_sql::pg_011: question=Qual foi o total mensal de produção por lote da fazenda Parousia em janeiro e fevereiro de 2026? || sql=SELECT 
  l.name AS lote,
  DATE_TRUNC('month', m.date_record)::date AS mes,
  SUM(m.value) AS total_producao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'
GROUP BY l.name, mes
ORDER BY mes; (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_011: {"planner_ms": 4580.98, "sql_generator_ms": 3260.02, "executor_repair_ms": 119.7} (Task: pg_011)
- **[KPI ID]** Consumo: 105 (Task: pg_012)
- **[Farm ID]** Parousia: 1 (Task: pg_012)
- **[Lote ID]** Lote B: 18 (Task: pg_012)
- **[solved_sql]** task_sql::pg_012: question=Como ficou a média mensal de consumo do Lote B da fazenda Parousia em janeiro e fevereiro de 2026? || sql=SELECT DATE_TRUNC('month', m.date_record)::date AS mes,
       AVG(m.value) AS media_consumo
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote B'
  AND k.name_kpi = 'Consumo'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'
GROUP BY mes
ORDER BY mes; (Task: pg_012)
- **[stage_metrics]** task_metrics::pg_012: {"planner_ms": 4679.97, "sql_generator_ms": 3216.07, "executor_repair_ms": 119.67} (Task: pg_012)
- **[Farm ID]** Parousia: 1 (Task: pg_013)
- **[KPI ID]** Feed Cost: 107 (Task: pg_013)
- **[solved_sql]** task_sql::pg_013: question=Em fevereiro de 2026 na fazenda Parousia, qual lote teve a maior média de custo de alimentação? || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_custo_alimentacao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Cost'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY media_custo_alimentacao DESC
LIMIT 1; (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_013: {"planner_ms": 4156.14, "sql_generator_ms": 3182.2, "executor_repair_ms": 118.59} (Task: pg_013)
- **[KPI ID]** Animais: 103 (Task: pg_014)
- **[Farm ID]** Parousia: 1 (Task: pg_014)
- **[solved_sql]** task_sql::pg_014: question=Quantos registros mensais entraram no cálculo de animais por lote em janeiro de 2026 na fazenda Parousia? || sql=SELECT l.name AS lote,
       m.date_record AS data_registro,
       m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Animais'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
ORDER BY l.name, m.date_record; (Task: pg_014)
- **[stage_metrics]** task_metrics::pg_014: {"planner_ms": 4260.59, "sql_generator_ms": 5245.18, "executor_repair_ms": 110.14} (Task: pg_014)
- **[Lote ID]** Lote C: 19 (Task: pg_015)
- **[Lote ID]** Lote E: 20 (Task: pg_015)
- **[solved_sql]** task_sql::pg_015: question=Compare o total mensal de consumo médio entre Lote C e Lote E em fevereiro de 2026 na fazenda Parousia. || sql=SELECT l.name AS lote,
       DATE_TRUNC('month', m.date_record)::date AS mes,
       SUM(m.value) AS total_consumo_medio
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'consumo_medio'
  AND l.name IN ('Lote C', 'Lote E')
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name, mes
ORDER BY mes; (Task: pg_015)
- **[stage_metrics]** task_metrics::pg_015: {"planner_ms": 4816.8, "sql_generator_ms": 3379.6, "executor_repair_ms": 106.01} (Task: pg_015)
- **[KPI ID]** Producao: 104 (Task: pg_016)
- **[Farm ID]** Parousia: 1 (Task: pg_016)
- **[solved_sql]** task_sql::pg_016: question=Quais foram os 3 maiores registros de produção em fevereiro de 2026 na fazenda Parousia? || sql=SELECT 
    l.name AS lote,
    m.date_record AS data_registro,
    m.value AS valor
FROM 
    public.measure m
JOIN 
    public.farm f ON f.id = m.farm_id
JOIN 
    public.lote l ON l.id = m.lote_id
JOIN 
    public.kpi k ON k.id = m.id_kpi_mea
WHERE 
    f.name = 'Parousia'
    AND k.name_kpi = 'Producao'
    AND m.date_record >= DATE '2026-02-01'
    AND m.date_record < DATE '2026-03-01'
ORDER BY 
    m.value DESC, 
    m.date_record DESC
LIMIT 3; (Task: pg_016)
- **[stage_metrics]** task_metrics::pg_016: {"planner_ms": 4122.81, "sql_generator_ms": 3323.53, "executor_repair_ms": 122.26} (Task: pg_016)
- **[KPI ID]** Feed Cost: 107 (Task: pg_017)
- **[Farm ID]** Parousia: 1 (Task: pg_017)
- **[solved_sql]** task_sql::pg_017: question=Quem liderou o ranking de custo de alimentação em janeiro de 2026 na fazenda Parousia? || sql=SELECT m.value, f.name AS farm_name, k.name_kpi AS kpi_name, l.name AS lote_name, m.date_record
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Cost'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
LIMIT 5; (Task: pg_017)
- **[stage_metrics]** task_metrics::pg_017: {"planner_ms": 4241.81, "sql_generator_ms": 8197.16, "executor_repair_ms": 121.3} (Task: pg_017)
- **[KPI ID]** DEL: 104 (Task: pg_018)
- **[Farm ID]** Parousia: 1 (Task: pg_018)
- **[solved_sql]** task_sql::pg_018: question=Mostre os 5 maiores valores de DEL em janeiro de 2026 na fazenda Parousia, com lote e dia. || sql=SELECT l.name AS lote,
       m.date_record AS data,
       m.value AS valor
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'DEL'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
ORDER BY m.value DESC
LIMIT 5; (Task: pg_018)
- **[stage_metrics]** task_metrics::pg_018: {"planner_ms": 3901.69, "sql_generator_ms": 3501.45, "executor_repair_ms": 117.67} (Task: pg_018)
- **[lote_id]** Lote A: 17 (Task: pg_019)
- **[lote_id]** Lote B: 18 (Task: pg_019)
- **[lote_id]** Lote C: 19 (Task: pg_019)
- **[farm_id]** Parousia: 1 (Task: pg_019)
- **[solved_sql]** task_sql::pg_019: question=No mês de fevereiro de 2026, qual lote teve o maior registro de consumo médio na fazenda Parousia? || sql=SELECT l.name AS lote,
       m.date_record AS data_registro,
       AVG(m.value) AS media_consumo
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'consumo_medio'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name, m.date_record
ORDER BY media_consumo DESC
LIMIT 1; (Task: pg_019)
- **[stage_metrics]** task_metrics::pg_019: {"planner_ms": 4477.37, "sql_generator_ms": 3230.54, "executor_repair_llm_ms": 2970.64, "executor_repair_attempts": 1.0, "executor_repair_ms": 3152.31} (Task: pg_019)
- **[kpi_id]** Producao: 104 (Task: pg_020)
- **[farm_id]** Parousia: 1 (Task: pg_020)
- **[solved_sql]** task_sql::pg_020: question=Para produção em fevereiro de 2026 na fazenda Parousia, mostre os três primeiros colocados do ranking mensal. || sql=SELECT 
    l.name AS lote,
    m.date_record AS data_registro,
    SUM(m.value) AS valor_producao
FROM 
    public.measure m
JOIN 
    public.farm f ON f.id = m.farm_id
JOIN 
    public.lote l ON l.id = m.lote_id
JOIN 
    public.kpi k ON k.id = m.id_kpi_mea
WHERE 
    f.name = 'Parousia'
    AND k.name_kpi = 'Producao'
    AND m.date_record >= DATE '2026-02-01'
    AND m.date_record < DATE '2026-03-01'
GROUP BY 
    l.name, m.date_record
ORDER BY 
    valor_producao DESC, m.date_record DESC
LIMIT 3; (Task: pg_020)
- **[stage_metrics]** task_metrics::pg_020: {"planner_ms": 4708.01, "sql_generator_ms": 6558.76, "executor_repair_ms": 113.05} (Task: pg_020)
- **[farm_id]** Parousia: 1 (Task: pg_021)
- **[kpi_id]** Producao: 104 (Task: pg_021)
- **[solved_sql]** task_sql::pg_021: question=Qual foi a média da nota de qualidade da produção por lote na fazenda Parousia em fevereiro de 2026? || sql=SELECT
  l.name AS lote,
  AVG(m.value) AS media_nota_qualidade
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_021)
- **[stage_metrics]** task_metrics::pg_021: {"planner_ms": 4453.8, "sql_generator_ms": 3140.17, "executor_repair_ms": 114.42} (Task: pg_021)
- **[Farm ID]** Parousia: 1 (Task: pg_022)
- **[KPI ID]** Feed Cost: 106 (Task: pg_022)
- **[solved_sql]** task_sql::pg_022: question=Quantas ocorrências marcadas como recomposição de histórico existem por lote para custo de alimentação na fazenda Parousia? || sql=WITH latest_events AS (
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
  WHERE f.name = 'Parousia'
    AND k.name_kpi = 'Feed Cost'
)
SELECT
  b.lote,
  COUNT(*) AS quantidade
FROM base b
WHERE b.is_backfill = true
GROUP BY b.lote
ORDER BY b.lote; (Task: pg_022)
- **[stage_metrics]** task_metrics::pg_022: {"planner_ms": 3507.22, "sql_generator_ms": 5180.78, "executor_repair_llm_ms": 3739.95, "executor_repair_attempts": 1.0, "executor_repair_ms": 3918.51} (Task: pg_022)
- **[KPI ID]** Consumo: 105 (Task: pg_023)
- **[Farm ID]** Parousia: 1 (Task: pg_023)
- **[solved_sql]** task_sql::pg_023: question=Mostre os 10 registros mais recentes de consumo com menor nota de qualidade na fazenda Parousia. || sql=SELECT
  l.name AS lote,
  m.date_record AS data,
  m.value AS valor
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'Consumo'
ORDER BY m.date_record DESC, m.value ASC
LIMIT 10; (Task: pg_023)
- **[stage_metrics]** task_metrics::pg_023: {"planner_ms": 3357.17, "sql_generator_ms": 4748.59, "executor_repair_llm_ms": 2836.48, "executor_repair_attempts": 2.0, "executor_repair_ms": 108.58} (Task: pg_023)
- **[kpi_id]** Producao: 104 (Task: pg_024)
- **[kpi_id]** DEL: 105 (Task: pg_024)
- **[farm_id]** Parousia: 1 (Task: pg_024)
- **[lote_id]** Lote A: 17 (Task: pg_024)
- **[solved_sql]** task_sql::pg_024: question=No Lote A da fazenda Parousia, compare a média da nota de qualidade entre produção e DEL. || sql=SELECT
  k.name_kpi AS indicador,
  AVG(m.value) AS media_nota_qualidade
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote A'
  AND k.name_kpi IN ('Producao', 'DEL')
GROUP BY k.name_kpi
ORDER BY k.name_kpi; (Task: pg_024)
- **[stage_metrics]** task_metrics::pg_024: {"planner_ms": 4025.78, "sql_generator_ms": 4362.1, "executor_repair_ms": 108.15} (Task: pg_024)
- **[stage_metrics]** task_metrics::pg_025: {"planner_ms": 3632.04, "sql_generator_ms": 3524.59, "executor_repair_ms": 63.64} (Task: pg_025)
- **[solved_sql]** task_sql::pg_026: question=Quais são os valores mais recentes de cada indicador complementar disponível? || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS valor,
  m.date_record AS data
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
ORDER BY l.id, m.date_record DESC; (Task: pg_026)
- **[stage_metrics]** task_metrics::pg_026: {"planner_ms": 3044.98, "sql_generator_ms": 3636.82, "executor_repair_ms": 120.27} (Task: pg_026)
- **[solved_sql]** task_sql::pg_027: question=Qual indicador complementar teve o maior valor na data mais recente disponível para ele? || sql=WITH latest_per_attr AS (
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
LIMIT 1; (Task: pg_027)
- **[stage_metrics]** task_metrics::pg_027: {"planner_ms": 2459.09, "sql_generator_ms": 2912.57, "executor_repair_ms": 123.03} (Task: pg_027)
- **[lote_id]** Lote A: 17 (Task: pg_028)
- **[farm_id]** Parousia: 1 (Task: pg_028)
- **[solved_sql]** task_sql::pg_028: question=Para cada indicador complementar, mostre a diferença entre o valor mais recente e o valor imediatamente anterior. || sql=WITH historico AS (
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
ORDER BY h.atributo; (Task: pg_028)
- **[stage_metrics]** task_metrics::pg_028: {"planner_ms": 3511.7, "sql_generator_ms": 5452.25, "executor_repair_ms": 120.06} (Task: pg_028)
- **[solved_sql]** task_sql::pg_029: question=Quais indicadores complementares têm valor mais recente acima da média histórica do próprio indicador? || sql=WITH latest_per_lote AS (
  SELECT 
    l.name AS lote,
    m.date_record AS data,
    m.value AS valor,
    k.name_kpi AS indicador,
    AVG(m.value) OVER (PARTITION BY k.id) AS avg_value,
    ROW_NUMBER() OVER (PARTITION BY l.id, k.id ORDER BY m.date_record DESC) as rn
  FROM public.measure m
  JOIN public.lote l ON l.id = m.lote_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
)
SELECT
  x.indicador,
  x.lote,
  x.data,
  x.valor
FROM latest_per_lote x
WHERE x.rn = 1 AND x.valor > x.avg_value
ORDER BY x.indicador, x.lote; (Task: pg_029)
- **[stage_metrics]** task_metrics::pg_029: {"planner_ms": 3629.11, "sql_generator_ms": 7232.91, "executor_repair_llm_ms": 3161.47, "executor_repair_attempts": 2.0, "executor_repair_ms": 6404.71} (Task: pg_029)
- **[solved_sql]** task_sql::pg_030: question=No histórico complementar, quais foram os três maiores registros já observados, com indicador, data e valor? || sql=SELECT
  d.atributo AS indicador,
  d.data_ref AS data,
  d.value AS valor
FROM public.dado_complementar d
ORDER BY d.value DESC, d.data_ref DESC
LIMIT 3; (Task: pg_030)
- **[stage_metrics]** task_metrics::pg_030: {"planner_ms": 2333.61, "sql_generator_ms": 3222.02, "executor_repair_ms": 110.72} (Task: pg_030)
- **[KPI_ID]** Producao: 104 (Task: pg_001)
- **[FARM_ID]** Parousia: 1 (Task: pg_001)
- **[LOTE_ID]** Lote A: 17 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Quais foram os valores de produção do Lote A da fazenda Parousia entre 1 e 7 de janeiro de 2026, mostrando dia e valor? || sql=SELECT m.date_record AS dia, m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote A'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-01-08'; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 3884.23, "sql_generator_ms": 4710.14, "executor_repair_ms": 107.07} (Task: pg_001)
- **[LOTE_ID]** Lote C: 19 (Task: pg_002)
- **[FARM_ID]** Parousia: 1 (Task: pg_002)
- **[solved_sql]** task_sql::pg_002: question=Mostre os registros de consumo do Lote C da fazenda Parousia no mês de fevereiro de 2026, com dia e valor. || sql=SELECT m.date_record AS data,
       m.value AS valor
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE l.name = 'Lote C'
  AND k.name_kpi = 'Consumo'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_002)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 3636.69, "sql_generator_ms": 2779.69, "executor_repair_ms": 106.74} (Task: pg_002)
- **[FARM_ID]** Parousia: 1 (Task: pg_003)
- **[LOTE_ID]** Lote E: 20 (Task: pg_003)
- **[solved_sql]** task_sql::pg_003: question=Qual foi o maior valor diário de receita do leite no Lote E da fazenda Parousia em fevereiro de 2026? || sql=SELECT m.date_record AS data_registro, m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote E'
  AND k.name_kpi = 'Receita do Leite'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
ORDER BY m.value DESC
LIMIT 1; (Task: pg_003)
- **[stage_metrics]** task_metrics::pg_003: {"planner_ms": 4520.59, "sql_generator_ms": 4979.88, "executor_repair_ms": 104.78} (Task: pg_003)
- **[KPI_ID]** preco_leite: 106 (Task: pg_004)
- **[FARM_ID]** Parousia: 1 (Task: pg_004)
- **[LOTE_ID]** Lote B: 18 (Task: pg_004)
- **[solved_sql]** task_sql::pg_004: question=Liste os dias em que o preço do leite ficou acima de 2,0 no Lote B da fazenda Parousia em janeiro de 2026. || sql=SELECT m.date_record AS data_registro,
       l.name AS lote,
       SUM(m.value) AS total_feed_cost
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND (l.name = 'Lote B' OR l.name = 'Lote C')
  AND k.name_kpi = 'Total Feed Cost'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
GROUP BY m.date_record, l.name
HAVING SUM(m.value) > 2.0; (Task: pg_004)
- **[stage_metrics]** task_metrics::pg_004: {"planner_ms": 3827.52, "sql_generator_ms": 5363.84, "executor_repair_llm_ms": 2968.94, "executor_repair_attempts": 1.0, "executor_repair_ms": 3187.9} (Task: pg_004)
- **[LOTE_ID]** Lote A: 17 (Task: pg_005)
- **[LOTE_ID]** Lote B: 18 (Task: pg_005)
- **[LOTE_ID]** Lote C: 19 (Task: pg_005)
- **[LOTE_ID]** Lote E: 20 (Task: pg_005)
- **[solved_sql]** task_sql::pg_005: question=Entre os lotes A, B, C e E da fazenda Parousia, qual teve o maior valor de produção em todo fevereiro de 2026? || sql=WITH latest_per_lote AS (
  SELECT DISTINCT ON (l.id)
    l.name AS lote,
    m.date_record AS data_registro,
    m.value AS valor
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.lote l ON l.id = m.lote_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  WHERE f.name = 'Parousia'
    AND l.name IN ('Lote A', 'Lote B', 'Lote C', 'Lote E')
    AND k.name_kpi = 'Producao'
    AND m.date_record >= DATE '2026-02-01'
    AND m.date_record < DATE '2026-03-01'
  ORDER BY l.id, m.date_record DESC
)
SELECT
  x.lote,
  x.data_registro,
  x.valor
FROM latest_per_lote x
ORDER BY x.valor DESC, x.data_registro DESC
LIMIT 1; (Task: pg_005)
- **[stage_metrics]** task_metrics::pg_005: {"planner_ms": 4464.03, "sql_generator_ms": 6907.66, "executor_repair_ms": 116.7} (Task: pg_005)
- **[KPI_ID]** Producao: 104 (Task: pg_006)
- **[FARM_ID]** Parousia: 1 (Task: pg_006)
- **[solved_sql]** task_sql::pg_006: question=Qual é o valor mais recente de produção de cada lote da fazenda Parousia? || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.date_record AS data,
  m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
ORDER BY l.id, m.date_record DESC; (Task: pg_006)
- **[stage_metrics]** task_metrics::pg_006: {"planner_ms": 3516.83, "sql_generator_ms": 3117.02, "executor_repair_ms": 104.62} (Task: pg_006)
- **[KPI_ID]** Consumo: 105 (Task: pg_007)
- **[FARM_ID]** Parousia: 1 (Task: pg_007)
- **[LOTE_ID]** Lote A: 17 (Task: pg_007)
- **[LOTE_ID]** Lote C: 19 (Task: pg_007)
- **[LOTE_ID]** Lote E: 21 (Task: pg_007)
- **[solved_sql]** task_sql::pg_007: question=Qual foi o último valor de consumo registrado nos lotes A, C e E da fazenda Parousia? || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.date_record AS data_registro,
  m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name IN ('Lote A', 'Lote C', 'Lote E')
  AND k.name_kpi = 'Consumo'
ORDER BY l.id, m.date_record DESC; (Task: pg_007)
- **[stage_metrics]** task_metrics::pg_007: {"planner_ms": 3777.13, "sql_generator_ms": 4588.91, "executor_repair_ms": 124.11} (Task: pg_007)
- **[FARM_ID]** Parousia: 1 (Task: pg_008)
- **[solved_sql]** task_sql::pg_008: question=No cenário mais recente da fazenda Parousia, quais lotes estão com valor zero para algum indicador? || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.date_record AS data_registro,
  m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND m.value = 0
ORDER BY l.id, m.date_record DESC; (Task: pg_008)
- **[stage_metrics]** task_metrics::pg_008: {"planner_ms": 3151.28, "sql_generator_ms": 3033.19, "executor_repair_ms": 115.01} (Task: pg_008)
- **[FARM_ID]** Parousia: 1 (Task: pg_009)
- **[KPI_ID]** preco_leite: 106 (Task: pg_009)
- **[solved_sql]** task_sql::pg_009: question=Entre os lotes da fazenda Parousia, qual possui o maior valor mais recente de preço do leite? || sql=WITH latest_per_lote AS (
  SELECT DISTINCT ON (l.id)
    l.name AS lote,
    m.date_record AS data_registro,
    m.value AS valor
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  JOIN public.lote l ON l.id = m.lote_id
  WHERE f.name = 'Parousia'
    AND k.name_kpi = 'Preço do leite'
  ORDER BY l.id, m.date_record DESC
)
SELECT
  x.lote,
  x.data_registro,
  x.valor
FROM latest_per_lote x
ORDER BY x.valor DESC, x.data_registro DESC
LIMIT 1; (Task: pg_009)
- **[stage_metrics]** task_metrics::pg_009: {"planner_ms": 3364.36, "sql_generator_ms": 4940.57, "executor_repair_llm_ms": 3122.3, "executor_repair_attempts": 4.0, "executor_repair_ms": 12635.13, "executor_empty_accepted": 1.0} (Task: pg_009)
- **[LOTE_ID]** Lote A: 17 (Task: pg_010)
- **[FARM_ID]** Parousia: 1 (Task: pg_010)
- **[solved_sql]** task_sql::pg_010: question=Mostre o último valor de gordura e proteína do Lote A da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  m.value AS gordura,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote A'
  AND k.name_kpi IN ('fat', 'pro')
ORDER BY l.id, m.date_record DESC; (Task: pg_010)
- **[stage_metrics]** task_metrics::pg_010: {"planner_ms": 3540.31, "sql_generator_ms": 2854.78, "executor_repair_ms": 103.94} (Task: pg_010)
- **[KPI_ID]** Producao: 104 (Task: pg_011)
- **[FARM_ID]** Parousia: 1 (Task: pg_011)
- **[solved_sql]** task_sql::pg_011: question=Qual foi o total mensal de produção por lote da fazenda Parousia em janeiro e fevereiro de 2026? || sql=SELECT 
  l.name AS lote,
  DATE_TRUNC('month', m.date_record)::date AS mes,
  SUM(m.value) AS total_producao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'
GROUP BY l.name, mes
ORDER BY mes; (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_011: {"planner_ms": 4451.28, "sql_generator_ms": 3006.86, "executor_repair_ms": 119.37} (Task: pg_011)
- **[FARM_ID]** Parousia: 1 (Task: pg_012)
- **[LOTE_ID]** Lote B: 18 (Task: pg_012)
- **[solved_sql]** task_sql::pg_012: question=Como ficou a média mensal de consumo do Lote B da fazenda Parousia em janeiro e fevereiro de 2026? || sql=SELECT DATE_TRUNC('month', measure.date_record)::date AS mes, AVG(measure.value) AS media_consumo
FROM public.measure measure
JOIN public.farm farm ON farm.id = measure.farm_id
JOIN public.kpi kpi ON kpi.id = measure.id_kpi_mea
JOIN public.lote lote ON lote.id = measure.lote_id
WHERE farm.name = 'Parousia'
  AND lote.name = 'Lote B'
  AND kpi.name_kpi = 'Consumo'
  AND measure.date_record >= DATE '2026-01-01'
  AND measure.date_record < DATE '2027-01-01'
GROUP BY mes
ORDER BY mes; (Task: pg_012)
- **[stage_metrics]** task_metrics::pg_012: {"planner_ms": 4557.21, "sql_generator_ms": 5151.7, "executor_repair_ms": 118.42} (Task: pg_012)
- **[FARM_ID]** Parousia: 1 (Task: pg_013)
- **[KPI_ID]** Feed Cost: 106 (Task: pg_013)
- **[solved_sql]** task_sql::pg_013: question=Em fevereiro de 2026 na fazenda Parousia, qual lote teve a maior média de custo de alimentação? || sql=SELECT m.value, f.name AS farm_name, k.name_kpi, l.name AS lote_name, m.date_record
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Cost'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
LIMIT 5; (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_013: {"planner_ms": 4190.51, "sql_generator_ms": 5439.5, "executor_repair_ms": 118.05} (Task: pg_013)
- **[KPI_ID]** Animais: 103 (Task: pg_014)
- **[FARM_ID]** Parousia: 1 (Task: pg_014)
- **[solved_sql]** task_sql::pg_014: question=Quantos registros mensais entraram no cálculo de animais por lote em janeiro de 2026 na fazenda Parousia? || sql=SELECT l.name AS lote,
       m.date_record AS data_registro,
       COUNT(m.id) AS registros_mensais
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Animais'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
GROUP BY l.name, m.date_record
ORDER BY l.name, m.date_record; (Task: pg_014)
- **[stage_metrics]** task_metrics::pg_014: {"planner_ms": 4276.68, "sql_generator_ms": 5175.48, "executor_repair_ms": 108.94} (Task: pg_014)
- **[LOTE_ID]** Lote C: 19 (Task: pg_015)
- **[LOTE_ID]** Lote E: 20 (Task: pg_015)
- **[solved_sql]** task_sql::pg_015: question=Compare o total mensal de consumo médio entre Lote C e Lote E em fevereiro de 2026 na fazenda Parousia. || sql=WITH monthly_consumption AS (
  SELECT 
    l.name AS lote,
    DATE_TRUNC('month', m.date_record)::date AS mes,
    SUM(m.value) AS total_consumo_medio
  FROM 
    measure m
  JOIN 
    farm f ON f.id = m.farm_id
  JOIN 
    lote l ON l.id = m.lote_id
  JOIN 
    kpi k ON k.id = m.id_kpi_mea
  WHERE 
    f.name = 'Parousia'
    AND l.name IN ('Lote C', 'Lote E')
    AND k.name_kpi = 'consumo_medio'
    AND m.date_record >= DATE '2026-02-01'
    AND m.date_record < DATE '2026-03-01'
  GROUP BY 
    l.name, mes
)
SELECT 
  lote,
  mes,
  total_consumo_medio
FROM 
  monthly_consumption
ORDER BY 
  mes, lote; (Task: pg_015)
- **[stage_metrics]** task_metrics::pg_015: {"planner_ms": 4613.01, "sql_generator_ms": 6781.42, "executor_repair_ms": 119.5} (Task: pg_015)
- **[KPI ID]** Producao: 104 (Task: pg_016)
- **[Farm ID]** Parousia: 1 (Task: pg_016)
- **[solved_sql]** task_sql::pg_016: question=Quais foram os 3 maiores registros de produção em fevereiro de 2026 na fazenda Parousia? || sql=SELECT 
    l.name AS lote,
    m.date_record AS data_registro,
    m.value AS valor
FROM 
    public.measure m
JOIN 
    public.farm f ON f.id = m.farm_id
JOIN 
    public.lote l ON l.id = m.lote_id
JOIN 
    public.kpi k ON k.id = m.id_kpi_mea
WHERE 
    f.name = 'Parousia'
    AND k.name_kpi = 'Producao'
    AND m.date_record >= DATE '2026-02-01'
    AND m.date_record < DATE '2026-03-01'
ORDER BY 
    m.value DESC, 
    m.date_record DESC
LIMIT 3; (Task: pg_016)
- **[stage_metrics]** task_metrics::pg_016: {"planner_ms": 3958.72, "sql_generator_ms": 3333.54, "executor_repair_ms": 111.01} (Task: pg_016)
- **[KPI ID]** Feed Cost: 106 (Task: pg_017)
- **[Farm ID]** Parousia: 1 (Task: pg_017)
- **[solved_sql]** task_sql::pg_017: question=Quem liderou o ranking de custo de alimentação em janeiro de 2026 na fazenda Parousia? || sql=SELECT m.value, f.name AS farm_name, k.name_kpi, l.name AS lote_name, m.date_record
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Cost'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
LIMIT 5; (Task: pg_017)
- **[stage_metrics]** task_metrics::pg_017: {"planner_ms": 4076.51, "sql_generator_ms": 5523.28, "executor_repair_ms": 115.39} (Task: pg_017)
- **[KPI ID]** DEL: 104 (Task: pg_018)
- **[Farm ID]** Parousia: 1 (Task: pg_018)
- **[solved_sql]** task_sql::pg_018: question=Mostre os 5 maiores valores de DEL em janeiro de 2026 na fazenda Parousia, com lote e dia. || sql=SELECT m.value, m.date_record, l.name AS lote_name
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE k.name_kpi = 'DEL'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
ORDER BY m.value DESC
LIMIT 5; (Task: pg_018)
- **[stage_metrics]** task_metrics::pg_018: {"planner_ms": 3696.44, "sql_generator_ms": 3423.85, "executor_repair_ms": 122.43} (Task: pg_018)
- **[lote_id]** Lote A: 17 (Task: pg_019)
- **[lote_id]** Lote B: 18 (Task: pg_019)
- **[lote_id]** Lote C: 19 (Task: pg_019)
- **[farm_id]** Parousia: 1 (Task: pg_019)
- **[solved_sql]** task_sql::pg_019: question=No mês de fevereiro de 2026, qual lote teve o maior registro de consumo médio na fazenda Parousia? || sql=SELECT l.name AS lote,
       m.date_record AS data_registro,
       AVG(m.value) AS media_consumo
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'consumo_medio'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name, m.date_record
ORDER BY media_consumo DESC
LIMIT 1; (Task: pg_019)
- **[stage_metrics]** task_metrics::pg_019: {"planner_ms": 4037.34, "sql_generator_ms": 3148.12, "executor_repair_llm_ms": 2916.16, "executor_repair_attempts": 1.0, "executor_repair_ms": 3088.68} (Task: pg_019)
- **[KPI ID]** Producao: 104 (Task: pg_020)
- **[farm_id]** Parousia: 1 (Task: pg_020)
- **[solved_sql]** task_sql::pg_020: question=Para produção em fevereiro de 2026 na fazenda Parousia, mostre os três primeiros colocados do ranking mensal. || sql=SELECT 
    l.name AS lote,
    m.date_record AS data_registro,
    SUM(m.value) AS valor_producao
FROM 
    public.measure m
JOIN 
    public.farm f ON f.id = m.farm_id
JOIN 
    public.lote l ON l.id = m.lote_id
JOIN 
    public.kpi k ON k.id = m.id_kpi_mea
WHERE 
    f.name = 'Parousia'
    AND k.name_kpi = 'Producao'
    AND m.date_record >= DATE '2026-02-01'
    AND m.date_record < DATE '2026-03-01'
GROUP BY 
    l.name, m.date_record
ORDER BY 
    valor_producao DESC, m.date_record DESC
LIMIT 3; (Task: pg_020)
- **[stage_metrics]** task_metrics::pg_020: {"planner_ms": 4664.71, "sql_generator_ms": 3374.29, "executor_repair_ms": 106.93} (Task: pg_020)
- **[farm_id]** Parousia: 1 (Task: pg_021)
- **[KPI ID]** Producao: 104 (Task: pg_021)
- **[solved_sql]** task_sql::pg_021: question=Qual foi a média da nota de qualidade da produção por lote na fazenda Parousia em fevereiro de 2026? || sql=SELECT
  l.name AS lote,
  AVG(m.value) AS media_nota_qualidade
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_021)
- **[stage_metrics]** task_metrics::pg_021: {"planner_ms": 4111.86, "sql_generator_ms": 8102.66, "executor_repair_ms": 105.91} (Task: pg_021)
- **[Farm ID]** Parousia: 1 (Task: pg_022)
- **[KPI ID]** Feed Cost: 107 (Task: pg_022)
- **[solved_sql]** task_sql::pg_022: question=Quantas ocorrências marcadas como recomposição de histórico existem por lote para custo de alimentação na fazenda Parousia? || sql=SELECT * FROM measure_event_history LIMIT 5; (Task: pg_022)
- **[stage_metrics]** task_metrics::pg_022: {"planner_ms": 3465.48, "sql_generator_ms": 4213.82, "executor_repair_ms": 105.96} (Task: pg_022)
- **[stage_metrics]** task_metrics::pg_023: {"planner_ms": 3089.83, "sql_generator_ms": 3082.03, "executor_repair_llm_ms": 2502.7, "executor_repair_attempts": 2.0, "executor_repair_ms": 5012.63} (Task: pg_023)
- **[KPI ID]** Producao: 104 (Task: pg_024)
- **[KPI ID]** DEL: 105 (Task: pg_024)
- **[Farm ID]** Parousia: 1 (Task: pg_024)
- **[Lote ID]** Lote A: 17 (Task: pg_024)
- **[solved_sql]** task_sql::pg_024: question=No Lote A da fazenda Parousia, compare a média da nota de qualidade entre produção e DEL. || sql=SELECT
  k.name_kpi AS indicador,
  AVG(m.value) AS media_nota_qualidade
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote A'
  AND k.name_kpi IN ('Producao', 'DEL')
GROUP BY k.name_kpi
ORDER BY k.name_kpi; (Task: pg_024)
- **[stage_metrics]** task_metrics::pg_024: {"planner_ms": 4072.97, "sql_generator_ms": 4094.22, "executor_repair_ms": 113.76} (Task: pg_024)
- **[stage_metrics]** task_metrics::pg_025: {"planner_ms": 3506.03, "sql_generator_ms": 5870.77, "executor_repair_ms": 63.45} (Task: pg_025)
- **[lote_id]** Lote A: 17 (Task: pg_026)
- **[farm_id]** Parousia: 1 (Task: pg_026)
- **[solved_sql]** task_sql::pg_026: question=Quais são os valores mais recentes de cada indicador complementar disponível? || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS valor,
  m.date_record AS data
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
ORDER BY l.id, m.date_record DESC; (Task: pg_026)
- **[stage_metrics]** task_metrics::pg_026: {"planner_ms": 3750.86, "sql_generator_ms": 3875.04, "executor_repair_ms": 120.8} (Task: pg_026)
- **[solved_sql]** task_sql::pg_027: question=Qual indicador complementar teve o maior valor na data mais recente disponível para ele? || sql=WITH latest_per_kpi AS (
  SELECT
    k.name_kpi,
    m.date_record,
    m.value,
    ROW_NUMBER() OVER (PARTITION BY k.name_kpi ORDER BY m.date_record DESC) AS rn
  FROM public.measure m
  JOIN public.kpi k ON k.id = m.id_kpi_mea
)
SELECT
  lpk.name_kpi AS indicador,
  lpk.date_record AS data
FROM latest_per_kpi lpk
WHERE lpk.rn = 1
ORDER BY lpk.value DESC, lpk.date_record DESC
LIMIT 1; (Task: pg_027)
- **[stage_metrics]** task_metrics::pg_027: {"planner_ms": 3171.59, "sql_generator_ms": 2846.14, "executor_repair_llm_ms": 2884.82, "executor_repair_attempts": 2.0, "executor_repair_ms": 109.75} (Task: pg_027)
- **[lote_id]** Lote A: 17 (Task: pg_028)
- **[lote_id]** Lote B: 18 (Task: pg_028)
- **[lote_id]** Lote C: 19 (Task: pg_028)
- **[solved_sql]** task_sql::pg_028: question=Para cada indicador complementar, mostre a diferença entre o valor mais recente e o valor imediatamente anterior. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.date_record AS data,
  m.value - LAG(m.value) OVER (PARTITION BY m.lote_id, m.id_kpi_mea ORDER BY m.date_record DESC) AS difference
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
ORDER BY l.id, m.date_record DESC; (Task: pg_028)
- **[stage_metrics]** task_metrics::pg_028: {"planner_ms": 3884.73, "sql_generator_ms": 3673.2, "executor_repair_llm_ms": 3021.45, "executor_repair_attempts": 4.0, "executor_repair_ms": 115.9} (Task: pg_028)
- **[lote_id]** Lote A: 17 (Task: pg_029)
- **[farm_id]** Parousia: 1 (Task: pg_029)
- **[solved_sql]** task_sql::pg_029: question=Quais indicadores complementares têm valor mais recente acima da média histórica do próprio indicador? || sql=WITH latest_per_lote AS (
  SELECT DISTINCT ON (l.id)
    l.name AS lote,
    m.date_record AS dia,
    m.value AS valor,
    k.name_kpi AS indicador
  FROM public.measure m
  JOIN public.lote l ON l.id = m.lote_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  ORDER BY l.id, m.date_record DESC
),
average_values AS (
  SELECT
    k.name_kpi AS indicador,
    AVG(m.value) AS avg_value
  FROM public.measure m
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  GROUP BY k.name_kpi
)
SELECT
  lpl.lote,
  lpl.dia,
  lpl.valor,
  lpl.indicador
FROM latest_per_lote lpl
JOIN average_values av ON av.indicador = lpl.indicador
WHERE lpl.valor > av.avg_value
ORDER BY lpl.lote, lpl.dia DESC; (Task: pg_029)
- **[stage_metrics]** task_metrics::pg_029: {"planner_ms": 3347.31, "sql_generator_ms": 8046.59, "executor_repair_ms": 114.76} (Task: pg_029)
- **[lote_id]** Lote A: 17 (Task: pg_030)
- **[lote_id]** Lote B: 18 (Task: pg_030)
- **[lote_id]** Lote C: 19 (Task: pg_030)
- **[solved_sql]** task_sql::pg_030: question=No histórico complementar, quais foram os três maiores registros já observados, com indicador, data e valor? || sql=SELECT
  d.atributo AS indicador,
  d.data_ref AS data,
  d.value AS valor
FROM public.dado_complementar d
WHERE d.id IN (
  SELECT id
  FROM public.dado_complementar
  ORDER BY value DESC, data_ref DESC
  LIMIT 3
); (Task: pg_030)
- **[stage_metrics]** task_metrics::pg_030: {"planner_ms": 2200.47, "sql_generator_ms": 3498.55, "executor_repair_ms": 111.73} (Task: pg_030)
- **[KPI ID]** Producao: 104 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Mostre a produção total da fazenda Parousia em 2026. || sql=SELECT SUM(m.value) AS producao_total_2026
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 4049.11, "sql_generator_ms": 2901.81, "executor_repair_ms": 117.65} (Task: pg_001)
- **[KPI ID]** Producao: 104 (Task: pg_002)
- **[farm_id]** Parousia: 1 (Task: pg_002)
- **[solved_sql]** task_sql::pg_002: question=Mostre a produção total da fazenda Parousia em janeiro de 2026. || sql=SELECT SUM(m.value) AS total_producao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'; (Task: pg_002)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 4312.65, "sql_generator_ms": 2920.68, "executor_repair_ms": 110.78} (Task: pg_002)
- **[farm_id]** Parousia: 1 (Task: pg_003)
- **[KPI ID]** Producao: 104 (Task: pg_003)
- **[solved_sql]** task_sql::pg_003: question=Mostre a media de producao por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT * FROM measure LIMIT 5; (Task: pg_003)
- **[stage_metrics]** task_metrics::pg_003: {"planner_ms": 4254.52, "sql_generator_ms": 2654.38, "executor_repair_ms": 113.38} (Task: pg_003)
- **[KPI ID]** Producao: 104 (Task: pg_004)
- **[farm_id]** Parousia: 1 (Task: pg_004)
- **[solved_sql]** task_sql::pg_004: question=Mostre a producao mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS producao_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
ORDER BY l.id, m.date_record DESC; (Task: pg_004)
- **[stage_metrics]** task_metrics::pg_004: {"planner_ms": 3623.75, "sql_generator_ms": 5244.49, "executor_repair_ms": 124.1} (Task: pg_004)
- **[farm_id]** Parousia: 1 (Task: pg_005)
- **[KPI ID]** Producao: 104 (Task: pg_005)
- **[solved_sql]** task_sql::pg_005: question=Mostre a produção total da fazenda Parousia em fevereiro de 2026. || sql=SELECT SUM(m.value) AS producao_total
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_005)
- **[stage_metrics]** task_metrics::pg_005: {"planner_ms": 3845.84, "sql_generator_ms": 3930.86, "executor_repair_ms": 121.86} (Task: pg_005)
- **[farm_id]** Parousia: 1 (Task: pg_006)
- **[kpi_id]** consumo_medio: 107 (Task: pg_006)
- **[solved_sql]** task_sql::pg_006: question=Qual lote teve a maior media de consumo_medio na fazenda Parousia em fevereiro de 2026? || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_consumo_medio
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'consumo_medio'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY media_consumo_medio DESC
LIMIT 1; (Task: pg_006)
- **[stage_metrics]** task_metrics::pg_006: {"planner_ms": 4273.64, "sql_generator_ms": 3233.69, "executor_repair_ms": 123.26} (Task: pg_006)
- **[kpi_id]** Feed Cost: 107 (Task: pg_007)
- **[farm_id]** Parousia: 1 (Task: pg_007)
- **[solved_sql]** task_sql::pg_007: question=Mostre a media de Feed Cost por lote na fazenda Parousia em janeiro de 2026. || sql=WITH filtered_data AS (
    SELECT 
        l.name AS lote,
        m.value AS feed_cost
    FROM 
        measure m
    JOIN 
        farm f ON f.id = m.farm_id
    JOIN 
        lote l ON l.id = m.lote_id
    JOIN 
        kpi k ON k.id = m.id_kpi_mea
    WHERE 
        f.name = 'Parousia'
        AND k.name_kpi = 'Feed Cost'
        AND m.date_record >= DATE '2026-01-01'
        AND m.date_record < DATE '2026-02-01'
)
SELECT 
    lote,
    AVG(feed_cost) AS media_feed_cost
FROM 
    filtered_data
GROUP BY 
    lote
ORDER BY 
    lote; (Task: pg_007)
- **[stage_metrics]** task_metrics::pg_007: {"planner_ms": 4306.35, "sql_generator_ms": 4451.94, "executor_repair_ms": 120.03} (Task: pg_007)
- **[farm_id]** Parousia: 1 (Task: pg_008)
- **[lote_id]** Lote D: 20 (Task: pg_008)
- **[solved_sql]** task_sql::pg_008: question=Mostre o DEL mais recente do lote D da fazenda Parousia. || sql=SELECT m.value AS del_mais_recente,
       m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote D'
  AND k.name_kpi = 'DEL'
ORDER BY m.date_record DESC
LIMIT 1; (Task: pg_008)
- **[stage_metrics]** task_metrics::pg_008: {"planner_ms": 3796.72, "sql_generator_ms": 2860.28, "executor_repair_ms": 118.38} (Task: pg_008)
- **[kpi_id]** Feed Efficiency: 108 (Task: pg_009)
- **[solved_sql]** task_sql::pg_009: question=Mostre a media de Feed Efficiency por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_feed_efficiency
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Efficiency'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_009)
- **[stage_metrics]** task_metrics::pg_009: {"planner_ms": 4316.15, "sql_generator_ms": 5717.82, "executor_repair_ms": 115.45} (Task: pg_009)
- **[kpi_id]** Marmitas: 106 (Task: pg_010)
- **[farm_id]** Parousia: 1 (Task: pg_010)
- **[lote_id]** Lote C: 19 (Task: pg_010)
- **[solved_sql]** task_sql::pg_010: question=Mostre o total de Marmitas do lote C da fazenda Parousia em janeiro e fevereiro de 2026. || sql=SELECT SUM(m.value) AS total_marmitas
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote C'
  AND k.name_kpi = 'Marmitas'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_010)
- **[stage_metrics]** task_metrics::pg_010: {"planner_ms": 4183.37, "sql_generator_ms": 4986.11, "executor_repair_ms": 184.3} (Task: pg_010)
- **[kpi_id]** preco_leite: 106 (Task: pg_011)
- **[farm_id]** Parousia: 1 (Task: pg_011)
- **[solved_sql]** task_sql::pg_011: question=Mostre o preco_leite mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS preco_leite_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'preco_leite'
ORDER BY l.id, m.date_record DESC; (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_011: {"planner_ms": 3581.64, "sql_generator_ms": 5672.33, "executor_repair_ms": 111.55} (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_012: {"planner_ms": 3412.01, "sql_generator_ms": 4725.78, "executor_repair_llm_ms": 2993.12, "executor_repair_attempts": 2.0, "executor_repair_ms": 6030.97} (Task: pg_012)
- **[kpi_id]** fat: 104 (Task: pg_013)
- **[kpi_id]** pro: 105 (Task: pg_013)
- **[farm_id]** Parousia: 1 (Task: pg_013)
- **[solved_sql]** task_sql::pg_013: question=Mostre as medias de gordura (fat) e proteina (pro) por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT 
    l.name AS lote,
    k.name_kpi AS metric,
    AVG(m.value) AS media
FROM 
    measure m
JOIN 
    farm f ON f.id = m.farm_id
JOIN 
    lote l ON l.id = m.lote_id
JOIN 
    kpi k ON k.id = m.id_kpi_mea
WHERE 
    f.name = 'Parousia'
    AND k.name_kpi IN ('fat', 'pro')
    AND m.date_record >= DATE '2026-02-01'
    AND m.date_record < DATE '2026-03-01'
GROUP BY 
    l.name, k.name_kpi
ORDER BY 
    l.name, k.name_kpi; (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_013: {"planner_ms": 4097.86, "sql_generator_ms": 4163.44, "executor_repair_ms": 120.68} (Task: pg_013)
- **[kpi_id]** Total Feed Cost: 108 (Task: pg_014)
- **[farm_id]** Parousia: 1 (Task: pg_014)
- **[solved_sql]** task_sql::pg_014: question=Liste os 3 maiores valores de Total Feed Cost da fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote,
       m.date_record AS data_registro,
       m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Total Feed Cost'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
ORDER BY m.value DESC
LIMIT 3; (Task: pg_014)
- **[stage_metrics]** task_metrics::pg_014: {"planner_ms": 4374.72, "sql_generator_ms": 3008.03, "executor_repair_ms": 114.66} (Task: pg_014)
- **[kpi_id]** Producao: 104 (Task: pg_015)
- **[farm_id]** Parousia: 1 (Task: pg_015)
- **[lote_id]** Lote A: 17 (Task: pg_015)
- **[lote_id]** Lote B: 18 (Task: pg_015)
- **[solved_sql]** task_sql::pg_015: question=Qual a diferenca da producao total entre Lote A e Lote B na fazenda Parousia em fevereiro de 2026 (A menos B)? || sql=WITH prod AS (
  SELECT l.name AS lote,
         SUM(m.value) AS soma_producao
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  JOIN public.lote l ON l.id = m.lote_id
  WHERE f.name = 'Parousia'
    AND k.name_kpi = 'Producao'
    AND l.name IN ('Lote A', 'Lote B')
    AND m.date_record >= DATE '2026-02-01'
    AND m.date_record < DATE '2026-03-01'
  GROUP BY l.name
)
SELECT (SELECT soma_producao FROM prod WHERE lote = 'Lote A') - 
       (SELECT soma_producao FROM prod WHERE lote = 'Lote B') AS diferenca_a_menos_b; (Task: pg_015)
- **[stage_metrics]** task_metrics::pg_015: {"planner_ms": 4302.75, "sql_generator_ms": 3541.47, "executor_repair_llm_ms": 3218.33, "executor_repair_attempts": 1.0, "executor_repair_ms": 3382.82} (Task: pg_015)
- **[kpi_id]** Producao: 104 (Task: pg_016)
- **[farm_id]** Parousia: 1 (Task: pg_016)
- **[solved_sql]** task_sql::pg_016: question=Quantas medicoes de Producao existem por lote na fazenda Parousia? || sql=SELECT
  l.name AS lote,
  COUNT(*) AS quantidade
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
GROUP BY l.name
ORDER BY l.name; (Task: pg_016)
- **[stage_metrics]** task_metrics::pg_016: {"planner_ms": 3646.75, "sql_generator_ms": 2639.09, "executor_repair_ms": 112.54} (Task: pg_016)
- **[kpi_id]** gordura: 104 (Task: pg_017)
- **[kpi_id]** proteina: 105 (Task: pg_017)
- **[kpi_id]** preco_leite: 106 (Task: pg_017)
- **[solved_sql]** task_sql::pg_017: question=Mostre o valor mais recente dos atributos gordura, proteina e preco da tabela dado_complementar. || sql=SELECT DISTINCT ON (dc.atributo)
  dc.atributo,
  dc.value AS valor_mais_recente,
  dc.data_ref AS data_ref
FROM public.dado_complementar dc
WHERE dc.atributo IN ('gordura', 'proteina', 'preco')
ORDER BY dc.atributo, dc.data_ref DESC; (Task: pg_017)
- **[stage_metrics]** task_metrics::pg_017: {"planner_ms": 3161.65, "sql_generator_ms": 4895.36, "executor_repair_ms": 116.73} (Task: pg_017)
- **[farm_id]** Parousia: 1 (Task: pg_018)
- **[kpi_id]** Producao: 104 (Task: pg_018)
- **[solved_sql]** task_sql::pg_018: question=Mostre a soma mensal de Producao da fazenda Parousia. || sql=SELECT DATE_TRUNC('month', m.date_record)::date AS mes, SUM(m.value) AS soma_producao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
GROUP BY mes
ORDER BY mes; (Task: pg_018)
- **[stage_metrics]** task_metrics::pg_018: {"planner_ms": 3686.51, "sql_generator_ms": 2976.39, "executor_repair_ms": 120.88} (Task: pg_018)
- **[kpi_id]** Producao: 104 (Task: pg_019)
- **[solved_sql]** task_sql::pg_019: question=Pela view mensal, mostre a soma de Producao por lote em fevereiro de 2026. || sql=SELECT m.value, m.date_record, l.name 
FROM measure m 
JOIN lote l ON l.id = m.lote_id 
WHERE m.date_record >= DATE '2026-02-01' AND m.date_record < DATE '2026-03-01' 
LIMIT 5; (Task: pg_019)
- **[stage_metrics]** task_metrics::pg_019: {"planner_ms": 4026.62, "sql_generator_ms": 4573.79, "executor_repair_ms": 108.35} (Task: pg_019)
- **[kpi_id]** Producao: 104 (Task: pg_020)
- **[farm_id]** Parousia: 1 (Task: pg_020)
- **[solved_sql]** task_sql::pg_020: question=Pela view enriquecida, mostre a media de quality_score de Producao por lote na fazenda Parousia entre janeiro e fevereiro de 2026. || sql=SELECT 
  l.name AS lote,
  AVG(m.value) AS media_quality_score
FROM 
  measure m
JOIN 
  farm f ON f.id = m.farm_id
JOIN 
  lote l ON l.id = m.lote_id
JOIN 
  kpi k ON k.id = m.id_kpi_mea
WHERE 
  f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY 
  l.name
ORDER BY 
  l.name; (Task: pg_020)
- **[stage_metrics]** task_metrics::pg_020: {"planner_ms": 4388.83, "sql_generator_ms": 4755.83, "executor_repair_ms": 110.3} (Task: pg_020)
- **[lote_id]** Lote A: 17 (Task: pg_001)
- **[farm_id]** Parousia: 1 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Quais foram os valores diários de volume produzido no Lote A da fazenda Parousia entre 1 e 7 de janeiro de 2026? || sql=SELECT m.date_record, SUM(m.value) AS volume_produzido
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote A'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-01-08'
GROUP BY m.date_record
ORDER BY m.date_record; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 4210.2, "sql_generator_ms": 4540.85, "executor_repair_ms": 114.38} (Task: pg_001)
- **[farm_id]** Parousia: 1 (Task: pg_002)
- **[lote_id]** Lote C: 19 (Task: pg_002)
- **[solved_sql]** task_sql::pg_002: question=Mostre os registros diários de ingestão no Lote C da fazenda Parousia em fevereiro de 2026. || sql=SELECT 
    m.date_record AS data_registro,
    m.value AS valor
FROM 
    public.measure m
JOIN 
    public.farm f ON f.id = m.farm_id
JOIN 
    public.lote l ON l.id = m.lote_id
WHERE 
    f.name = 'Parousia'
    AND l.name = 'Lote C'
    AND m.date_record >= DATE '2026-02-01'
    AND m.date_record < DATE '2026-03-01'
ORDER BY 
    m.date_record; (Task: pg_002)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 3757.72, "sql_generator_ms": 4881.41, "executor_repair_ms": 105.86} (Task: pg_002)
- **[lote_id]** Lote E: 19 (Task: pg_003)
- **[farm_id]** Parousia: 1 (Task: pg_003)
- **[solved_sql]** task_sql::pg_003: question=Qual foi o maior valor diário de faturamento com leite no Lote E da fazenda Parousia em fevereiro de 2026? || sql=SELECT m.date_record, m.value
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE l.name = 'Lote E'
  AND k.name_kpi = 'Faturamento com leite'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
LIMIT 5; (Task: pg_003)
- **[stage_metrics]** task_metrics::pg_003: {"planner_ms": 3961.63, "sql_generator_ms": 8422.53, "executor_repair_llm_ms": 2858.65, "executor_repair_attempts": 4.0, "executor_repair_ms": 11773.83, "executor_empty_accepted": 1.0} (Task: pg_003)
- **[lote_id]** Lote B: 18 (Task: pg_004)
- **[farm_id]** Parousia: 1 (Task: pg_004)
- **[solved_sql]** task_sql::pg_004: question=Em quais dias de janeiro de 2026 o valor de venda do litro no Lote B da fazenda Parousia ficou acima de 2,0? || sql=SELECT m.date_record, m.value
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote B'
  AND k.name_kpi = 'Valor de venda do litro'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
  AND m.value > 2.0
LIMIT 5; (Task: pg_004)
- **[stage_metrics]** task_metrics::pg_004: {"planner_ms": 3813.97, "sql_generator_ms": 8340.87, "executor_repair_llm_ms": 3125.97, "executor_repair_attempts": 4.0, "executor_repair_ms": 12745.57, "executor_empty_accepted": 1.0} (Task: pg_004)
- **[farm_id]** Parousia: 1 (Task: pg_005)
- **[lote_id]** Lote A: 17 (Task: pg_005)
- **[lote_id]** Lote B: 18 (Task: pg_005)
- **[lote_id]** Lote C: 19 (Task: pg_005)
- **[lote_id]** Lote E: 20 (Task: pg_005)
- **[solved_sql]** task_sql::pg_005: question=Entre os lotes A, B, C e E da fazenda Parousia, qual teve o maior valor diário de volume produzido em fevereiro de 2026? || sql=WITH latest_per_lote AS (
  SELECT DISTINCT ON (l.id)
    l.name AS lote,
    m.date_record AS data_registro,
    m.value AS valor
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.lote l ON l.id = m.lote_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  WHERE f.name = 'Parousia'
    AND l.name IN ('Lote A', 'Lote B', 'Lote C', 'Lote E')
    AND k.name_kpi = 'Volume Produzido'
    AND m.date_record >= DATE '2026-02-01'
    AND m.date_record < DATE '2026-03-01'
  ORDER BY l.id, m.date_record DESC
)
SELECT
  x.lote,
  x.data_registro,
  x.valor
FROM latest_per_lote x
ORDER BY x.valor DESC, x.data_registro DESC
LIMIT 1; (Task: pg_005)
- **[stage_metrics]** task_metrics::pg_005: {"planner_ms": 4432.05, "sql_generator_ms": 5664.21, "executor_repair_llm_ms": 3456.18, "executor_repair_attempts": 4.0, "executor_repair_ms": 14189.96, "executor_empty_accepted": 1.0} (Task: pg_005)
- **[lote_id]** Lote A: 17 (Task: pg_001)
- **[farm_id]** Parousia: 1 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Quais foram os valores diários de volume produzido no Lote A da fazenda Parousia entre 1 e 7 de janeiro de 2026? || sql=SELECT m.date_record AS data,
       SUM(m.value) AS volume_produzido
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote A'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-01-08'
GROUP BY m.date_record
ORDER BY m.date_record; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 3966.91, "sql_generator_ms": 5287.84, "executor_repair_ms": 121.59} (Task: pg_001)
- **[farm_id]** Parousia: 1 (Task: pg_002)
- **[lote_id]** Lote C: 19 (Task: pg_002)
- **[solved_sql]** task_sql::pg_002: question=Mostre os valores diários de ingestão do Lote C da fazenda Parousia em fevereiro de 2026. || sql=SELECT m.date_record AS data_registro,
       m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote C'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_002)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 3781.89, "sql_generator_ms": 2684.48, "executor_repair_ms": 97.56} (Task: pg_002)
- **[lote_id]** Lote E: 20 (Task: pg_003)
- **[farm_id]** Parousia: 1 (Task: pg_003)
- **[solved_sql]** task_sql::pg_003: question=Qual foi o maior valor de faturamento com leite no Lote E da fazenda Parousia em fevereiro de 2026? || sql=SELECT m.id, m.value, m.date_record, k.name_kpi, l.name AS lote_name
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE l.name = 'Lote E'
  AND k.name_kpi = 'Faturamento com leite'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
LIMIT 5; (Task: pg_003)
- **[stage_metrics]** task_metrics::pg_003: {"planner_ms": 3851.58, "sql_generator_ms": 4698.56, "executor_repair_llm_ms": 2705.04, "executor_repair_attempts": 4.0, "executor_repair_ms": 11184.9, "executor_empty_accepted": 1.0} (Task: pg_003)
- **[solved_sql]** task_sql::pg_004: question=Em quais dias de janeiro de 2026 o valor de venda do litro no Lote B da fazenda Parousia ficou acima de 2,0? || sql=SELECT m.date_record, m.value
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote B'
  AND k.name_kpi = 'Valor de venda do litro'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
  AND m.value > 2.0
LIMIT 5; (Task: pg_004)
- **[stage_metrics]** task_metrics::pg_004: {"planner_ms": 3795.9, "sql_generator_ms": 5168.57, "executor_repair_llm_ms": 3031.37, "executor_repair_attempts": 4.0, "executor_repair_ms": 12392.13, "executor_empty_accepted": 1.0} (Task: pg_004)
- **[lote_id]** Lote A: 17 (Task: pg_001)
- **[kpi_id]** Producao: 104 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Mostre os valores diários de volume produzido no Lote A entre 1 e 7 de janeiro de 2026. || sql=SELECT l.name AS lote,
       m.date_record AS data_registro,
       SUM(m.value) AS volume_produzido
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
WHERE l.name = 'Lote A'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-01-08'
GROUP BY l.name, m.date_record
ORDER BY m.date_record; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 3524.56, "sql_generator_ms": 4324.19, "executor_repair_ms": 109.12} (Task: pg_001)
- **[lote_id]** Lote B: 18 (Task: pg_002)
- **[solved_sql]** task_sql::pg_002: question=Mostre os valores diários de volume produzido no Lote B entre 1 e 7 de janeiro de 2026. || sql=SELECT m.date_record,
       SUM(m.value) AS volume_produzido
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
WHERE l.name = 'Lote B'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-01-08'
GROUP BY m.date_record
ORDER BY m.date_record; (Task: pg_002)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 3555.01, "sql_generator_ms": 2631.65, "executor_repair_ms": 121.11} (Task: pg_002)
- **[lote_id]** Lote C: 19 (Task: pg_003)
- **[solved_sql]** task_sql::pg_003: question=Mostre os valores diários de ingestão no Lote C entre 1 e 7 de fevereiro de 2026. || sql=SELECT m.date_record AS data_registro,
       m.value AS valor
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
WHERE l.name = 'Lote C'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-02-08'; (Task: pg_003)
- **[stage_metrics]** task_metrics::pg_003: {"planner_ms": 3496.54, "sql_generator_ms": 2523.91, "executor_repair_ms": 100.58} (Task: pg_003)
- **[lote_id]** Lote E: 20 (Task: pg_004)
- **[solved_sql]** task_sql::pg_004: question=Mostre os valores diários de ingestão no Lote E entre 1 e 7 de fevereiro de 2026. || sql=SELECT m.date_record, m.value
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
WHERE l.name = 'Lote E'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-02-08'
LIMIT 5; (Task: pg_004)
- **[stage_metrics]** task_metrics::pg_004: {"planner_ms": 3392.62, "sql_generator_ms": 4737.76, "executor_repair_llm_ms": 2550.43, "executor_repair_attempts": 4.0, "executor_repair_ms": 106.14} (Task: pg_004)
- **[lote_id]** Lote A: 17 (Task: pg_005)
- **[solved_sql]** task_sql::pg_005: question=Qual foi a média de volume produzido no Lote A em fevereiro de 2026? || sql=SELECT AVG(m.value) AS media_volume_produzido
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE l.name = 'Lote A'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_005)
- **[stage_metrics]** task_metrics::pg_005: {"planner_ms": 3469.49, "sql_generator_ms": 2593.36, "executor_repair_ms": 120.05} (Task: pg_005)
- **[lote_id]** Lote B: 18 (Task: pg_006)
- **[solved_sql]** task_sql::pg_006: question=Qual foi a média de volume produzido no Lote B em fevereiro de 2026? || sql=SELECT AVG(m.value) AS media_volume_produzido
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
WHERE l.name = 'Lote B'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_006)
- **[stage_metrics]** task_metrics::pg_006: {"planner_ms": 3467.94, "sql_generator_ms": 3706.24, "executor_repair_ms": 115.16} (Task: pg_006)
- **[lote_id]** Lote A: 17 (Task: pg_007)
- **[solved_sql]** task_sql::pg_007: question=Qual foi o total de volume produzido no Lote A em fevereiro de 2026? || sql=SELECT SUM(m.value) AS total_volume_produzido
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
WHERE l.name = 'Lote A'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_007)
- **[stage_metrics]** task_metrics::pg_007: {"planner_ms": 3772.97, "sql_generator_ms": 3642.04, "executor_repair_ms": 108.18} (Task: pg_007)
- **[lote_id]** Lote C: 19 (Task: pg_008)
- **[solved_sql]** task_sql::pg_008: question=Qual foi o total de ingestão no Lote C em fevereiro de 2026? || sql=SELECT SUM(m.value) AS total_ingestao
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
WHERE l.name = 'Lote C'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_008)
- **[stage_metrics]** task_metrics::pg_008: {"planner_ms": 3643.1, "sql_generator_ms": 4377.19, "executor_repair_ms": 169.82} (Task: pg_008)
- **[lote_id]** Lote E: 20 (Task: pg_009)
- **[solved_sql]** task_sql::pg_009: question=Qual foi o maior valor de faturamento com leite no Lote E em fevereiro de 2026? || sql=SELECT l.name AS lote, m.date_record AS data_registro, m.value AS valor
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE l.name = 'Lote E'
  AND k.name_kpi = 'Faturamento com Leite'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
ORDER BY m.value DESC
LIMIT 1; (Task: pg_009)
- **[stage_metrics]** task_metrics::pg_009: {"planner_ms": 3614.04, "sql_generator_ms": 7011.6, "executor_repair_llm_ms": 2675.59, "executor_repair_attempts": 4.0, "executor_repair_ms": 10978.56, "executor_empty_accepted": 1.0} (Task: pg_009)
- **[lote_id]** Lote E: 20 (Task: pg_010)
- **[solved_sql]** task_sql::pg_010: question=Qual foi o menor valor de faturamento com leite no Lote E em fevereiro de 2026? || sql=SELECT m.value, k.name_kpi, l.name
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE l.name = 'Lote E'
  AND k.name_kpi = 'Faturamento Leite'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
LIMIT 5; (Task: pg_010)
- **[stage_metrics]** task_metrics::pg_010: {"planner_ms": 3270.98, "sql_generator_ms": 8060.97, "executor_repair_llm_ms": 2560.22, "executor_repair_attempts": 4.0, "executor_repair_ms": 10488.22, "executor_empty_accepted": 1.0} (Task: pg_010)
- **[lote_id]** Lote A: 17 (Task: pg_011)
- **[solved_sql]** task_sql::pg_011: question=Quantos registros de volume produzido existem no Lote A em fevereiro de 2026? || sql=SELECT COUNT(*) AS registros
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE l.name = 'Lote A'
  AND k.name_kpi = 'Volume Produzido'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_011: {"planner_ms": 3503.63, "sql_generator_ms": 4105.21, "executor_repair_ms": 112.22} (Task: pg_011)
- **[lote_id]** Lote C: 19 (Task: pg_012)
- **[solved_sql]** task_sql::pg_012: question=Quantos registros de ingestão existem no Lote C em fevereiro de 2026? || sql=SELECT COUNT(*) AS count_records
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
WHERE l.name = 'Lote C'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_012)
- **[stage_metrics]** task_metrics::pg_012: {"planner_ms": 3311.46, "sql_generator_ms": 2420.91, "executor_repair_ms": 118.24} (Task: pg_012)
- **[lote_id]** Lote A: 17 (Task: pg_013)
- **[lote_id]** Lote B: 18 (Task: pg_013)
- **[lote_id]** Lote C: 19 (Task: pg_013)
- **[solved_sql]** task_sql::pg_013: question=Qual foi a média de ingestão por lote em fevereiro de 2026? || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_ingestao
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'fat'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_013: {"planner_ms": 3331.67, "sql_generator_ms": 4446.87, "executor_repair_llm_ms": 2608.54, "executor_repair_attempts": 4.0, "executor_repair_ms": 132.46} (Task: pg_013)
- **[lote_id]** Lote A: 17 (Task: pg_014)
- **[lote_id]** Lote B: 18 (Task: pg_014)
- **[lote_id]** Lote C: 19 (Task: pg_014)
- **[solved_sql]** task_sql::pg_014: question=Qual foi o total de volume produzido por lote em fevereiro de 2026? || sql=SELECT m.lote_id, SUM(m.value) AS total_volume
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Aroeira'
  AND k.name_kpi = 'Total Feed Cost'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY m.lote_id
ORDER BY total_volume DESC; (Task: pg_014)
- **[stage_metrics]** task_metrics::pg_014: {"planner_ms": 4047.48, "sql_generator_ms": 6091.7, "executor_repair_llm_ms": 3247.6, "executor_repair_attempts": 4.0, "executor_repair_ms": 12557.44, "executor_empty_accepted": 1.0} (Task: pg_014)
- **[kpi_id]** Producao: 106 (Task: pg_015)
- **[lote_id]** Lote A: 17 (Task: pg_015)
- **[lote_id]** Lote B: 18 (Task: pg_015)
- **[lote_id]** Lote C: 19 (Task: pg_015)
- **[solved_sql]** task_sql::pg_015: question=Qual foi o valor mais recente de volume produzido de cada lote? || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS volume_produzido,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'Volume Produzido'
ORDER BY l.id, m.date_record DESC; (Task: pg_015)
- **[stage_metrics]** task_metrics::pg_015: {"planner_ms": 3395.87, "sql_generator_ms": 4001.84, "executor_repair_llm_ms": 3021.81, "executor_repair_attempts": 4.0, "executor_repair_ms": 11835.62, "executor_empty_accepted": 1.0} (Task: pg_015)
- **[kpi_id]** fat: 104 (Task: pg_016)
- **[lote_id]** Lote A: 17 (Task: pg_016)
- **[lote_id]** Lote B: 18 (Task: pg_016)
- **[lote_id]** Lote C: 19 (Task: pg_016)
- **[solved_sql]** task_sql::pg_016: question=Qual foi o valor mais recente de ingestão de cada lote? || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS valor,
  m.date_record AS data
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
ORDER BY l.id, m.date_record DESC; (Task: pg_016)
- **[stage_metrics]** task_metrics::pg_016: {"planner_ms": 2537.98, "sql_generator_ms": 3595.94, "executor_repair_ms": 118.7} (Task: pg_016)
- **[kpi_id]** preco_leite: 106 (Task: pg_017)
- **[lote_id]** Lote A: 17 (Task: pg_017)
- **[lote_id]** Lote B: 18 (Task: pg_017)
- **[lote_id]** Lote C: 19 (Task: pg_017)
- **[solved_sql]** task_sql::pg_017: question=Mostre os valores mais recentes de venda do litro por lote. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS valor,
  m.date_record AS data
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'Venda do litro'
ORDER BY l.id, m.date_record DESC; (Task: pg_017)
- **[stage_metrics]** task_metrics::pg_017: {"planner_ms": 3314.72, "sql_generator_ms": 6280.12, "executor_repair_llm_ms": 3039.31, "executor_repair_attempts": 4.0, "executor_repair_ms": 12041.12, "executor_empty_accepted": 1.0} (Task: pg_017)
- **[kpi_id]** faturamento_leite: Desperdicio Faturamento (Task: pg_018)
- **[lote_id]** Lote A: 17 (Task: pg_018)
- **[lote_id]** Lote B: 18 (Task: pg_018)
- **[lote_id]** Lote C: 19 (Task: pg_018)
- **[solved_sql]** task_sql::pg_018: question=Mostre os valores mais recentes de faturamento com leite por lote. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS faturamento_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'Faturamento com leite'
ORDER BY l.id, m.date_record DESC; (Task: pg_018)
- **[stage_metrics]** task_metrics::pg_018: {"planner_ms": 3150.5, "sql_generator_ms": 3948.6, "executor_repair_llm_ms": 3112.92, "executor_repair_attempts": 4.0, "executor_repair_ms": 13026.54, "executor_empty_accepted": 1.0} (Task: pg_018)
- **[KPI ID]** Volume Produzido: 105 (Task: pg_019)
- **[Lote ID]** Lote A: 17 (Task: pg_019)
- **[Lote ID]** Lote B: 18 (Task: pg_019)
- **[Lote ID]** Lote C: 19 (Task: pg_019)
- **[solved_sql]** task_sql::pg_019: question=Quais lotes têm valor mais recente de volume produzido maior que 2400? || sql=SELECT DISTINCT ON (l.id)
       l.name AS lote,
       m.date_record AS data_registro,
       m.value AS valor
FROM public.measure m
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE k.name_kpi = 'Volume Produzido'
  AND m.value > 2400
ORDER BY l.id, m.date_record DESC; (Task: pg_019)
- **[stage_metrics]** task_metrics::pg_019: {"planner_ms": 3162.24, "sql_generator_ms": 4924.07, "executor_repair_llm_ms": 2379.85, "executor_repair_attempts": 4.0, "executor_repair_ms": 9871.0, "executor_empty_accepted": 1.0} (Task: pg_019)
- **[threshold]** Ingestão: 30 (Task: pg_020)
- **[lote_id]** Lote A: 17 (Task: pg_020)
- **[lote_id]** Lote B: 18 (Task: pg_020)
- **[lote_id]** Lote C: 19 (Task: pg_020)
- **[solved_sql]** task_sql::pg_020: question=Quais lotes têm valor mais recente de ingestão maior que 30? || sql=SELECT m.lote_id, m.date_record, m.value
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'Ingestion'
AND m.value > 30
ORDER BY m.lote_id, m.date_record DESC; (Task: pg_020)
- **[stage_metrics]** task_metrics::pg_020: {"planner_ms": 3554.44, "sql_generator_ms": 5292.03, "executor_repair_llm_ms": 2853.74, "executor_repair_attempts": 4.0, "executor_repair_ms": 11792.85, "executor_empty_accepted": 1.0} (Task: pg_020)
- **[solved_sql]** task_sql::pg_021: question=Quantos registros existem para cada indicador complementar? || sql=SELECT 
  l.name AS lote,
  COUNT(*) AS quantidade
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
GROUP BY l.name
ORDER BY l.name; (Task: pg_021)
- **[stage_metrics]** task_metrics::pg_021: {"planner_ms": 3129.97, "sql_generator_ms": 4006.85, "executor_repair_ms": 103.96} (Task: pg_021)
- **[solved_sql]** task_sql::pg_022: question=Qual é a média de valor de cada indicador complementar? || sql=SELECT k.name_kpi, l.name AS lote_name, AVG(m.value) AS media_valor
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
GROUP BY k.name_kpi, l.name
ORDER BY k.name_kpi, l.name; (Task: pg_022)
- **[stage_metrics]** task_metrics::pg_022: {"planner_ms": 3212.75, "sql_generator_ms": 2830.1, "executor_repair_ms": 112.81} (Task: pg_022)
- **[lote_id]** Lote A: 17 (Task: pg_023)
- **[lote_id]** Lote B: 18 (Task: pg_023)
- **[lote_id]** Lote C: 19 (Task: pg_023)
- **[solved_sql]** task_sql::pg_023: question=Qual é o maior valor já registrado para cada indicador complementar? || sql=SELECT l.name AS lote,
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
LIMIT 1; (Task: pg_023)
- **[stage_metrics]** task_metrics::pg_023: {"planner_ms": 3383.24, "sql_generator_ms": 4128.18, "executor_repair_llm_ms": 2771.63, "executor_repair_attempts": 2.0, "executor_repair_ms": 5900.64, "executor_empty_accepted": 1.0} (Task: pg_023)
- **[solved_sql]** task_sql::pg_024: question=Qual é o menor valor já registrado para cada indicador complementar? || sql=SELECT k.name_kpi, MIN(d.value) AS menor_valor
FROM dado_complementar d
JOIN measure m ON d.id = m.id
JOIN kpi k ON m.id_kpi_mea = k.id
GROUP BY k.name_kpi
ORDER BY k.name_kpi; (Task: pg_024)
- **[stage_metrics]** task_metrics::pg_024: {"planner_ms": 3315.65, "sql_generator_ms": 5823.9, "executor_repair_llm_ms": 3636.93, "executor_repair_attempts": 4.0, "executor_repair_ms": 14570.35, "executor_empty_accepted": 1.0} (Task: pg_024)
- **[stage_metrics]** task_metrics::pg_025: {"planner_ms": 3115.48, "sql_generator_ms": 4258.38, "executor_repair_ms": 58.46, "executor_repair_llm_ms": 3345.48, "executor_repair_attempts": 4.0} (Task: pg_025)
- **[lote_id]** Lote A: 17 (Task: pg_026)
- **[lote_id]** Lote B: 18 (Task: pg_026)
- **[lote_id]** Lote C: 19 (Task: pg_026)
- **[solved_sql]** task_sql::pg_026: question=Na data mais recente do histórico complementar, quais indicadores têm valor maior que zero? || sql=SELECT DISTINCT ON (d.id) d.atributo AS name_kpi, d.data_ref, d.value 
FROM dado_complementar d
JOIN kpi k ON k.name_kpi = d.atributo
WHERE d.value > 0 
ORDER BY d.id, d.data_ref DESC; (Task: pg_026)
- **[stage_metrics]** task_metrics::pg_026: {"planner_ms": 2909.58, "sql_generator_ms": 4516.65, "executor_repair_llm_ms": 3572.55, "executor_repair_attempts": 4.0, "executor_repair_ms": 14358.49, "executor_empty_accepted": 1.0} (Task: pg_026)
- **[stage_metrics]** task_metrics::pg_027: {"planner_ms": 2431.71, "sql_generator_ms": 2522.89, "executor_repair_llm_ms": 2661.02, "executor_repair_attempts": 2.0, "executor_repair_ms": 4626.96} (Task: pg_027)
- **[stage_metrics]** task_metrics::pg_028: {"planner_ms": 2443.91, "sql_generator_ms": 2886.49, "executor_repair_llm_ms": 2079.16, "executor_repair_attempts": 2.0, "executor_repair_ms": 4482.52} (Task: pg_028)
- **[KPI ID]** Volume Produzido: 105 (Task: pg_029)
- **[solved_sql]** task_sql::pg_029: question=Qual foi a média de volume produzido da fazenda em fevereiro de 2026? || sql=SELECT * FROM measure LIMIT 5; (Task: pg_029)
- **[stage_metrics]** task_metrics::pg_029: {"planner_ms": 4104.62, "sql_generator_ms": 4229.97, "executor_repair_llm_ms": 2815.28, "executor_repair_attempts": 4.0, "executor_repair_ms": 119.54} (Task: pg_029)
- **[solved_sql]** task_sql::pg_030: question=Qual foi o total de ingestão da fazenda em fevereiro de 2026? || sql=SELECT m.value, f.name AS farm_name, k.name_kpi, m.date_record
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'em'
  AND k.name_kpi = 'Total Ingestion'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
LIMIT 5; (Task: pg_030)
- **[stage_metrics]** task_metrics::pg_030: {"planner_ms": 4033.56, "sql_generator_ms": 6046.68, "executor_repair_ms": 13520.13, "executor_repair_llm_ms": 3376.59, "executor_repair_attempts": 4.0, "executor_empty_accepted": 1.0} (Task: pg_030)
- **[kpi_id]** Producao: 106 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Mostre a produção total da fazenda Parousia em 2026. || sql=SELECT
  SUM(m.value) AS producao_total
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 3433.29, "sql_generator_ms": 4057.78, "executor_repair_llm_ms": 2798.45, "executor_repair_attempts": 2.0, "executor_repair_ms": 120.33} (Task: pg_001)
- **[kpi_id]** Producao: 106 (Task: pg_002)
- **[solved_sql]** task_sql::pg_002: question=Mostre a produção total da fazenda Parousia em janeiro de 2026. || sql=SELECT SUM(m.value) AS producao_total
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'; (Task: pg_002)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 3473.46, "sql_generator_ms": 4048.0, "executor_repair_llm_ms": 2639.71, "executor_repair_attempts": 2.0, "executor_repair_ms": 174.64} (Task: pg_002)
- **[kpi_id]** Producao: 106 (Task: pg_003)
- **[solved_sql]** task_sql::pg_003: question=Mostre a media de producao por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT
  l.name AS lote,
  AVG(m.value) AS media_producao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_003)
- **[stage_metrics]** task_metrics::pg_003: {"planner_ms": 4211.84, "sql_generator_ms": 2932.64, "executor_repair_ms": 126.23} (Task: pg_003)
- **[kpi_id]** Producao: 106 (Task: pg_004)
- **[solved_sql]** task_sql::pg_004: question=Mostre a producao mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.date_record AS data,
  m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
ORDER BY l.id, m.date_record DESC; (Task: pg_004)
- **[stage_metrics]** task_metrics::pg_004: {"planner_ms": 3439.54, "sql_generator_ms": 4482.39, "executor_repair_ms": 105.72} (Task: pg_004)
- **[kpi_id]** Producao: 106 (Task: pg_005)
- **[solved_sql]** task_sql::pg_005: question=Mostre a produção total da fazenda Parousia em fevereiro de 2026. || sql=SELECT
  SUM(m.value) AS total_producao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_005)
- **[stage_metrics]** task_metrics::pg_005: {"planner_ms": 3636.41, "sql_generator_ms": 4237.4, "executor_repair_ms": 114.91} (Task: pg_005)
- **[lote_id]** Lote A: 17 (Task: pg_006)
- **[farm_id]** Parousia: 1 (Task: pg_006)
- **[solved_sql]** task_sql::pg_006: question=Qual lote teve a maior media de consumo_medio na fazenda Parousia em fevereiro de 2026? || sql=SELECT
  l.name AS lote,
  m.date_record AS data,
  m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'consumo_medio'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name, m.date_record, m.value
ORDER BY AVG(m.value) DESC, m.date_record DESC
LIMIT 1; (Task: pg_006)
- **[stage_metrics]** task_metrics::pg_006: {"planner_ms": 4034.48, "sql_generator_ms": 5950.87, "executor_repair_ms": 110.48} (Task: pg_006)
- **[kpi_id]** Feed Cost: 107 (Task: pg_007)
- **[farm_id]** Parousia: 1 (Task: pg_007)
- **[solved_sql]** task_sql::pg_007: question=Mostre a media de Feed Cost por lote na fazenda Parousia em janeiro de 2026. || sql=SELECT
  l.name AS lote,
  AVG(m.value) AS media_feed_cost
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Cost'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_007)
- **[stage_metrics]** task_metrics::pg_007: {"planner_ms": 4396.39, "sql_generator_ms": 3153.83, "executor_repair_ms": 114.98} (Task: pg_007)
- **[farm_id]** Parousia: 1 (Task: pg_008)
- **[lote_id]** Lote D: 20 (Task: pg_008)
- **[solved_sql]** task_sql::pg_008: question=Mostre o DEL mais recente do lote D da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  m.date_record AS data,
  m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote D'
  AND k.name_kpi = 'DEL'
ORDER BY l.id, m.date_record DESC; (Task: pg_008)
- **[stage_metrics]** task_metrics::pg_008: {"planner_ms": 3528.7, "sql_generator_ms": 2775.42, "executor_repair_ms": 116.85} (Task: pg_008)
- **[kpi_id]** Feed Efficiency: 108 (Task: pg_009)
- **[solved_sql]** task_sql::pg_009: question=Mostre a media de Feed Efficiency por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT
  l.name AS lote,
  AVG(m.value) AS media_feed_efficiency
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Efficiency'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_009)
- **[stage_metrics]** task_metrics::pg_009: {"planner_ms": 4380.36, "sql_generator_ms": 3076.49, "executor_repair_ms": 113.64} (Task: pg_009)
- **[kpi_id]** Marmitas: 106 (Task: pg_010)
- **[farm_id]** Parousia: 1 (Task: pg_010)
- **[lote_id]** Lote C: 19 (Task: pg_010)
- **[solved_sql]** task_sql::pg_010: question=Mostre o total de Marmitas do lote C da fazenda Parousia em janeiro e fevereiro de 2026. || sql=SELECT
  SUM(m.value) AS total_marmitas
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote C'
  AND k.name_kpi = 'Marmitas'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_010)
- **[stage_metrics]** task_metrics::pg_010: {"planner_ms": 4158.33, "sql_generator_ms": 3004.55, "executor_repair_ms": 111.16} (Task: pg_010)
- **[kpi_id]** preco_leite: 106 (Task: pg_011)
- **[farm_id]** Parousia: 1 (Task: pg_011)
- **[solved_sql]** task_sql::pg_011: question=Mostre o preco_leite mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.date_record AS data,
  m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'preco_leite'
ORDER BY l.id, m.date_record DESC; (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_011: {"planner_ms": 3536.05, "sql_generator_ms": 4539.7, "executor_repair_ms": 118.96} (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_012: {"planner_ms": 3398.22, "sql_generator_ms": 3235.29, "executor_repair_llm_ms": 3075.21, "executor_repair_attempts": 2.0, "executor_repair_ms": 6114.81} (Task: pg_012)
- **[kpi_id]** fat: 104 (Task: pg_013)
- **[kpi_id]** pro: 105 (Task: pg_013)
- **[farm_id]** Parousia: 1 (Task: pg_013)
- **[solved_sql]** task_sql::pg_013: question=Mostre as medias de gordura (fat) e proteina (pro) por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT
  l.name AS lote,
  m.date_record AS data,
  AVG(m.value) AS media_gordura_proteina
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi IN ('fat', 'pro')
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name, m.date_record
ORDER BY l.name, m.date_record; (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_013: {"planner_ms": 3820.96, "sql_generator_ms": 3117.91, "executor_repair_ms": 117.73} (Task: pg_013)
- **[kpi_id]** Total Feed Cost: 108 (Task: pg_014)
- **[solved_sql]** task_sql::pg_014: question=Liste os 3 maiores valores de Total Feed Cost da fazenda Parousia em fevereiro de 2026. || sql=SELECT
  m.date_record AS data,
  f.name AS fazenda,
  l.name AS lote,
  m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Total Feed Cost'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
ORDER BY m.value DESC
LIMIT 3; (Task: pg_014)
- **[stage_metrics]** task_metrics::pg_014: {"planner_ms": 3385.03, "sql_generator_ms": 3092.81, "executor_repair_llm_ms": 2672.1, "executor_repair_attempts": 2.0, "executor_repair_ms": 106.45} (Task: pg_014)
- **[lote_id]** Lote A: 17 (Task: pg_015)
- **[lote_id]** Lote B: 18 (Task: pg_015)
- **[solved_sql]** task_sql::pg_015: question=Qual a diferenca da producao total entre Lote A e Lote B na fazenda Parousia em fevereiro de 2026 (A menos B)? || sql=WITH total_production AS (
  SELECT 
    l.name AS lote_name,
    SUM(m.value) AS total_producao
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.lote l ON l.id = m.lote_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  WHERE f.name = 'Parousia'
    AND k.name_kpi = 'Producao'
    AND m.date_record >= DATE '2026-02-01'
    AND m.date_record < DATE '2026-03-01'
  GROUP BY l.name
)
SELECT 
  (SELECT total_producao FROM total_production WHERE lote_name = 'Lote A') -
  (SELECT total_producao FROM total_production WHERE lote_name = 'Lote B') AS diferenca_producao; (Task: pg_015)
- **[stage_metrics]** task_metrics::pg_015: {"planner_ms": 4251.88, "sql_generator_ms": 8565.89, "executor_repair_ms": 112.05} (Task: pg_015)
- **[kpi_id]** Producao: 104 (Task: pg_016)
- **[farm_id]** Parousia: 1 (Task: pg_016)
- **[solved_sql]** task_sql::pg_016: question=Quantas medicoes de Producao existem por lote na fazenda Parousia? || sql=SELECT
  l.name AS lote,
  COUNT(*) AS quantidade
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
GROUP BY l.name
ORDER BY l.name; (Task: pg_016)
- **[stage_metrics]** task_metrics::pg_016: {"planner_ms": 3652.54, "sql_generator_ms": 2624.43, "executor_repair_ms": 104.34} (Task: pg_016)
- **[dado_complementar]** gordura: 82 (Task: pg_017)
- **[dado_complementar]** proteina: 87 (Task: pg_017)
- **[dado_complementar]** preco: 92 (Task: pg_017)
- **[solved_sql]** task_sql::pg_017: question=Mostre o valor mais recente dos atributos gordura, proteina e preco da tabela dado_complementar. || sql=SELECT DISTINCT ON (dc.atributo)
  dc.atributo,
  dc.value,
  dc.data_ref
FROM public.dado_complementar dc
WHERE dc.atributo IN ('gordura', 'proteina', 'preco')
ORDER BY dc.atributo, dc.data_ref DESC; (Task: pg_017)
- **[stage_metrics]** task_metrics::pg_017: {"planner_ms": 3109.63, "sql_generator_ms": 2381.69, "executor_repair_ms": 111.31} (Task: pg_017)
- **[farm_id]** Parousia: 1 (Task: pg_018)
- **[kpi_id]** Producao: 104 (Task: pg_018)
- **[solved_sql]** task_sql::pg_018: question=Mostre a soma mensal de Producao da fazenda Parousia. || sql=SELECT
  DATE_TRUNC('month', m.date_record)::date AS mes,
  SUM(m.value) AS soma_producao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
GROUP BY DATE_TRUNC('month', m.date_record)::date
ORDER BY mes; (Task: pg_018)
- **[stage_metrics]** task_metrics::pg_018: {"planner_ms": 3739.5, "sql_generator_ms": 2647.49, "executor_repair_ms": 116.52} (Task: pg_018)
- **[kpi_id]** Producao: 104 (Task: pg_019)
- **[lote_id]** Lote A: 17 (Task: pg_019)
- **[lote_id]** Lote B: 18 (Task: pg_019)
- **[solved_sql]** task_sql::pg_019: question=Pela view mensal, mostre a soma de Producao por lote em fevereiro de 2026. || sql=SELECT
  l.name AS lote,
  DATE_TRUNC('month', m.date_record)::date AS mes,
  SUM(m.value) AS soma_producao
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name, mes
ORDER BY mes, lote; (Task: pg_019)
- **[stage_metrics]** task_metrics::pg_019: {"planner_ms": 3911.8, "sql_generator_ms": 5383.35, "executor_repair_llm_ms": 2619.9, "executor_repair_attempts": 2.0, "executor_repair_ms": 109.22} (Task: pg_019)
- **[solved_sql]** task_sql::pg_020: question=Pela view enriquecida, mostre a media de quality_score de Producao por lote na fazenda Parousia entre janeiro e fevereiro de 2026. || sql=SELECT * FROM measure LIMIT 5; (Task: pg_020)
- **[stage_metrics]** task_metrics::pg_020: {"planner_ms": 4218.44, "sql_generator_ms": 4861.44, "executor_repair_ms": 103.78} (Task: pg_020)
- **[kpi_id]** Producao: 104 (Task: pg_001)
- **[farm_id]** Parousia: 1 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Mostre a produção total da fazenda Parousia em 2026. || sql=SELECT
  SUM(m.value) AS producao_total
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 3690.84, "sql_generator_ms": 4704.69, "executor_repair_ms": 116.24} (Task: pg_001)
- **[farm_id]** Parousia: 1 (Task: pg_002)
- **[kpi_id]** Producao: 104 (Task: pg_002)
- **[solved_sql]** task_sql::pg_002: question=Mostre a produção total da fazenda Parousia em janeiro de 2026. || sql=SELECT
  SUM(m.value) AS total_producao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'; (Task: pg_002)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 3834.78, "sql_generator_ms": 2856.23, "executor_repair_ms": 118.12} (Task: pg_002)
- **[kpi_id]** Producao: 104 (Task: pg_003)
- **[farm_id]** Parousia: 1 (Task: pg_003)
- **[solved_sql]** task_sql::pg_003: question=Mostre a media de producao por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT
  l.name AS lote,
  AVG(m.value) AS media_producao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_003)
- **[stage_metrics]** task_metrics::pg_003: {"planner_ms": 4364.73, "sql_generator_ms": 3098.8, "executor_repair_ms": 108.6} (Task: pg_003)
- **[farm_id]** Parousia: 1 (Task: pg_004)
- **[kpi_id]** Producao: 104 (Task: pg_004)
- **[solved_sql]** task_sql::pg_004: question=Mostre a producao mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.date_record AS data,
  m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
ORDER BY l.id, m.date_record DESC; (Task: pg_004)
- **[stage_metrics]** task_metrics::pg_004: {"planner_ms": 3667.75, "sql_generator_ms": 4816.4, "executor_repair_ms": 117.75} (Task: pg_004)
- **[kpi_id]** Producao: 104 (Task: pg_005)
- **[farm_id]** Parousia: 1 (Task: pg_005)
- **[solved_sql]** task_sql::pg_005: question=Mostre a produção total da fazenda Parousia em fevereiro de 2026. || sql=SELECT SUM(m.value) AS total_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_005)
- **[stage_metrics]** task_metrics::pg_005: {"planner_ms": 3866.57, "sql_generator_ms": 4574.04, "executor_repair_llm_ms": 2703.86, "executor_repair_attempts": 2.0, "executor_repair_ms": 171.95} (Task: pg_005)
- **[farm_id]** Parousia: 1 (Task: pg_006)
- **[kpi_id]** consumo_medio: 105 (Task: pg_006)
- **[solved_sql]** task_sql::pg_006: question=Qual lote teve a maior media de consumo_medio na fazenda Parousia em fevereiro de 2026? || sql=SELECT
  l.name AS lote,
  m.date_record AS data,
  m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'consumo_medio'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name, m.date_record, m.value
ORDER BY AVG(m.value) DESC, m.date_record DESC
LIMIT 1; (Task: pg_006)
- **[stage_metrics]** task_metrics::pg_006: {"planner_ms": 4214.13, "sql_generator_ms": 6188.16, "executor_repair_ms": 114.52} (Task: pg_006)
- **[kpi_id]** Feed Cost: 107 (Task: pg_007)
- **[farm_id]** Parousia: 1 (Task: pg_007)
- **[solved_sql]** task_sql::pg_007: question=Mostre a media de Feed Cost por lote na fazenda Parousia em janeiro de 2026. || sql=SELECT
  l.name AS lote,
  AVG(m.value) AS media_feed_cost
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Cost'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_007)
- **[stage_metrics]** task_metrics::pg_007: {"planner_ms": 4589.59, "sql_generator_ms": 3194.45, "executor_repair_ms": 127.22} (Task: pg_007)
- **[farm_id]** Parousia: 1 (Task: pg_008)
- **[lote_id]** Lote D: 20 (Task: pg_008)
- **[solved_sql]** task_sql::pg_008: question=Mostre o DEL mais recente do lote D da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  m.value AS metric,
  m.date_record AS data
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote D'
  AND k.name_kpi = 'DEL'
ORDER BY l.id, m.date_record DESC; (Task: pg_008)
- **[stage_metrics]** task_metrics::pg_008: {"planner_ms": 3620.18, "sql_generator_ms": 2815.91, "executor_repair_ms": 108.7} (Task: pg_008)
- **[kpi_id]** Feed Efficiency: 108 (Task: pg_009)
- **[farm_id]** Parousia: 1 (Task: pg_009)
- **[solved_sql]** task_sql::pg_009: question=Mostre a media de Feed Efficiency por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT
  l.name AS lote,
  AVG(m.value) AS media_feed_efficiency
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Efficiency'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_009)
- **[stage_metrics]** task_metrics::pg_009: {"planner_ms": 4406.88, "sql_generator_ms": 3124.0, "executor_repair_ms": 108.51} (Task: pg_009)
- **[kpi_id]** Marmitas: 106 (Task: pg_010)
- **[farm_id]** Parousia: 1 (Task: pg_010)
- **[lote_id]** Lote C: 19 (Task: pg_010)
- **[solved_sql]** task_sql::pg_010: question=Mostre o total de Marmitas do lote C da fazenda Parousia em janeiro e fevereiro de 2026. || sql=SELECT
  SUM(m.value) AS total_marmitas
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote C'
  AND k.name_kpi = 'Marmitas'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_010)
- **[stage_metrics]** task_metrics::pg_010: {"planner_ms": 4108.73, "sql_generator_ms": 3043.49, "executor_repair_ms": 122.15} (Task: pg_010)
- **[kpi_id]** preco_leite: 106 (Task: pg_011)
- **[farm_id]** Parousia: 1 (Task: pg_011)
- **[solved_sql]** task_sql::pg_011: question=Mostre o preco_leite mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.date_record AS data,
  m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'preco_leite'
ORDER BY l.id, m.date_record DESC; (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_011: {"planner_ms": 3651.06, "sql_generator_ms": 4710.31, "executor_repair_ms": 116.3} (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_012: {"planner_ms": 4002.06, "sql_generator_ms": 5133.89, "executor_repair_llm_ms": 2802.82, "executor_repair_attempts": 2.0, "executor_repair_ms": 5598.46} (Task: pg_012)
- **[kpi_id]** fat: 104 (Task: pg_013)
- **[kpi_id]** pro: 105 (Task: pg_013)
- **[farm_id]** Parousia: 1 (Task: pg_013)
- **[solved_sql]** task_sql::pg_013: question=Mostre as medias de gordura (fat) e proteina (pro) por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT
  l.name AS lote,
  AVG(CASE WHEN k.name_kpi = 'fat' THEN m.value END) AS media_gordura,
  AVG(CASE WHEN k.name_kpi = 'pro' THEN m.value END) AS media_proteina
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi IN ('fat', 'pro')
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_013: {"planner_ms": 4114.94, "sql_generator_ms": 3391.12, "executor_repair_ms": 118.19} (Task: pg_013)
- **[kpi_id]** Total Feed Cost: 107 (Task: pg_014)
- **[farm_id]** Parousia: 1 (Task: pg_014)
- **[solved_sql]** task_sql::pg_014: question=Liste os 3 maiores valores de Total Feed Cost da fazenda Parousia em fevereiro de 2026. || sql=SELECT
  m.date_record AS data,
  f.name AS fazenda,
  l.name AS lote,
  m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Total Feed Cost'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
ORDER BY m.value DESC
LIMIT 3; (Task: pg_014)
- **[stage_metrics]** task_metrics::pg_014: {"planner_ms": 3430.91, "sql_generator_ms": 3130.1, "executor_repair_llm_ms": 2785.31, "executor_repair_attempts": 2.0, "executor_repair_ms": 116.36} (Task: pg_014)
- **[lote_id]** Lote A: 17 (Task: pg_015)
- **[lote_id]** Lote B: 18 (Task: pg_015)
- **[solved_sql]** task_sql::pg_015: question=Qual a diferenca da producao total entre Lote A e Lote B na fazenda Parousia em fevereiro de 2026 (A menos B)? || sql=WITH lote_producao AS (
  SELECT 
    l.name AS lote,
    SUM(m.value) AS total_producao
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.lote l ON l.id = m.lote_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  WHERE f.name = 'Parousia'
    AND k.name_kpi = 'Producao'
    AND m.date_record >= DATE '2026-02-01'
    AND m.date_record < DATE '2026-03-01'
  GROUP BY l.name
)
SELECT 
  (SELECT total_producao FROM lote_producao WHERE lote = 'Lote A') - 
  (SELECT total_producao FROM lote_producao WHERE lote = 'Lote B') AS diferenca_producao; (Task: pg_015)
- **[stage_metrics]** task_metrics::pg_015: {"planner_ms": 4447.82, "sql_generator_ms": 8306.73, "executor_repair_ms": 110.15} (Task: pg_015)
- **[kpi_id]** Producao: 104 (Task: pg_016)
- **[farm_id]** Parousia: 1 (Task: pg_016)
- **[solved_sql]** task_sql::pg_016: question=Quantas medicoes de Producao existem por lote na fazenda Parousia? || sql=SELECT
  l.name AS lote,
  COUNT(*) AS quantidade
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
GROUP BY l.name
ORDER BY l.name; (Task: pg_016)
- **[stage_metrics]** task_metrics::pg_016: {"planner_ms": 3811.08, "sql_generator_ms": 4414.47, "executor_repair_ms": 119.87} (Task: pg_016)
- **[KPI]** gordura: fat (Task: pg_017)
- **[KPI]** proteina: pro (Task: pg_017)
- **[KPI]** preco: preco_leite (Task: pg_017)
- **[solved_sql]** task_sql::pg_017: question=Mostre o valor mais recente dos atributos gordura, proteina e preco da tabela dado_complementar. || sql=SELECT DISTINCT ON (dc.atributo)
  dc.atributo,
  dc.value,
  dc.data_ref
FROM public.dado_complementar dc
WHERE dc.atributo IN ('gordura', 'proteina', 'preco')
ORDER BY dc.atributo, dc.data_ref DESC; (Task: pg_017)
- **[stage_metrics]** task_metrics::pg_017: {"planner_ms": 3174.95, "sql_generator_ms": 2505.38, "executor_repair_ms": 125.22} (Task: pg_017)
- **[farm_id]** Parousia: 1 (Task: pg_018)
- **[kpi_id]** Producao: 104 (Task: pg_018)
- **[solved_sql]** task_sql::pg_018: question=Mostre a soma mensal de Producao da fazenda Parousia. || sql=SELECT 
  DATE_TRUNC('month', m.date_record)::date AS mes,
  SUM(m.value) AS soma_producao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
GROUP BY mes
ORDER BY mes; (Task: pg_018)
- **[stage_metrics]** task_metrics::pg_018: {"planner_ms": 3724.03, "sql_generator_ms": 2705.84, "executor_repair_ms": 114.17} (Task: pg_018)
- **[kpi_id]** Producao: 104 (Task: pg_019)
- **[solved_sql]** task_sql::pg_019: question=Pela view mensal, mostre a soma de Producao por lote em fevereiro de 2026. || sql=SELECT
  l.name AS lote,
  m.date_record AS data,
  SUM(m.value) AS sum_measure_value
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'Producao'
  AND DATE_TRUNC('month', m.date_record)::date = DATE '2026-02-01'
GROUP BY l.name, m.date_record
ORDER BY l.name, m.date_record; (Task: pg_019)
- **[stage_metrics]** task_metrics::pg_019: {"planner_ms": 4039.47, "sql_generator_ms": 4779.55, "executor_repair_llm_ms": 2684.4, "executor_repair_attempts": 1.0, "executor_repair_ms": 2864.72} (Task: pg_019)
- **[solved_sql]** task_sql::pg_020: question=Pela view enriquecida, mostre a media de quality_score de Producao por lote na fazenda Parousia entre janeiro e fevereiro de 2026. || sql=SELECT 
  m.date_record, 
  m.value, 
  f.name AS farm_name, 
  l.name AS lote_name, 
  k.name_kpi 
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-03-01'
LIMIT 5; (Task: pg_020)
- **[stage_metrics]** task_metrics::pg_020: {"planner_ms": 4404.79, "sql_generator_ms": 6037.01, "executor_repair_ms": 108.89} (Task: pg_020)
- **[lote_id]** Lote A: 17 (Task: pg_001)
- **[id_kpi_mea]** Producao: 104 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Mostre os valores diários de volume produzido no Lote A entre 1 e 7 de janeiro de 2026. || sql=SELECT * FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote A'
  AND k.name_kpi = 'Producao'
  AND m.date_record BETWEEN DATE '2026-01-01' AND DATE '2026-01-07'
LIMIT 5; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 3985.2, "sql_generator_ms": 5481.52, "executor_repair_llm_ms": 2653.08, "executor_repair_attempts": 4.0, "executor_repair_ms": 119.4} (Task: pg_001)
- **[lote_id]** Lote B: 18 (Task: pg_002)
- **[solved_sql]** task_sql::pg_002: question=Mostre os valores diários de volume produzido no Lote B entre 1 e 7 de janeiro de 2026. || sql=SELECT m.date_record AS data, m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote B'
  AND k.name_kpi = 'Producao'
  AND m.date_record BETWEEN DATE '2026-01-01' AND DATE '2026-01-07'
ORDER BY m.date_record
LIMIT 5; (Task: pg_002)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 4252.99, "sql_generator_ms": 7186.02, "executor_repair_llm_ms": 2665.01, "executor_repair_attempts": 4.0, "executor_repair_ms": 103.0} (Task: pg_002)
- **[lote_id]** Lote C: 19 (Task: pg_003)
- **[solved_sql]** task_sql::pg_003: question=Mostre os valores diários de ingestão no Lote C entre 1 e 7 de fevereiro de 2026. || sql=SELECT *
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote C'
  AND k.name_kpi = 'Ingestao'
  AND m.date_record BETWEEN DATE '2026-02-01' AND DATE '2026-02-07'
LIMIT 5; (Task: pg_003)
- **[stage_metrics]** task_metrics::pg_003: {"planner_ms": 4055.88, "sql_generator_ms": 4800.98, "executor_repair_llm_ms": 2829.1, "executor_repair_attempts": 4.0, "executor_repair_ms": 11675.57, "executor_empty_accepted": 1.0} (Task: pg_003)
- **[lote_id]** Lote E: 20 (Task: pg_004)
- **[solved_sql]** task_sql::pg_004: question=Mostre os valores diários de ingestão no Lote E entre 1 e 7 de fevereiro de 2026. || sql=SELECT * FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote E'
  AND k.name_kpi = 'Ingestao'
  AND m.date_record BETWEEN DATE '2026-02-01' AND DATE '2026-02-07'
LIMIT 5; (Task: pg_004)
- **[stage_metrics]** task_metrics::pg_004: {"planner_ms": 4262.37, "sql_generator_ms": 6172.46, "executor_repair_llm_ms": 2847.09, "executor_repair_attempts": 4.0, "executor_repair_ms": 11679.9, "executor_empty_accepted": 1.0} (Task: pg_004)
- **[lote_id]** Lote A: 17 (Task: pg_005)
- **[kpi_id]** Producao: 104 (Task: pg_005)
- **[solved_sql]** task_sql::pg_005: question=Qual foi a média de volume produzido no Lote A em fevereiro de 2026? || sql=SELECT *
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote A'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
LIMIT 5; (Task: pg_005)
- **[stage_metrics]** task_metrics::pg_005: {"planner_ms": 4087.41, "sql_generator_ms": 5310.38, "executor_repair_llm_ms": 2548.52, "executor_repair_attempts": 4.0, "executor_repair_ms": 108.73} (Task: pg_005)
- **[lote_id]** Lote B: 18 (Task: pg_006)
- **[solved_sql]** task_sql::pg_006: question=Qual foi a média de volume produzido no Lote B em fevereiro de 2026? || sql=SELECT
  AVG(m.value) AS valor_medio
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE l.name = 'Lote B'
  AND k.name_kpi = 'Volume Produzido'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_006)
- **[stage_metrics]** task_metrics::pg_006: {"planner_ms": 4269.56, "sql_generator_ms": 4764.45, "executor_repair_llm_ms": 2634.38, "executor_repair_attempts": 4.0, "executor_repair_ms": 10934.76, "executor_empty_accepted": 1.0} (Task: pg_006)
- **[lote_id]** Lote A: 17 (Task: pg_007)
- **[kpi_id]** Producao: 104 (Task: pg_007)
- **[solved_sql]** task_sql::pg_007: question=Qual foi o total de volume produzido no Lote A em fevereiro de 2026? || sql=SELECT
  SUM(m.value) AS total_volume
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE l.name = 'Lote A'
  AND k.name_kpi = 'Volume Produzido'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_007)
- **[stage_metrics]** task_metrics::pg_007: {"planner_ms": 3909.27, "sql_generator_ms": 4698.35, "executor_repair_llm_ms": 2648.75, "executor_repair_attempts": 4.0, "executor_repair_ms": 10970.94, "executor_empty_accepted": 1.0} (Task: pg_007)
- **[lote_id]** Lote C: 19 (Task: pg_008)
- **[solved_sql]** task_sql::pg_008: question=Qual foi o total de ingestão no Lote C em fevereiro de 2026? || sql=SELECT
  SUM(m.value) AS total_ingestao
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
WHERE l.name = 'Lote C'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_008)
- **[stage_metrics]** task_metrics::pg_008: {"planner_ms": 3785.99, "sql_generator_ms": 4032.07, "executor_repair_llm_ms": 2658.98, "executor_repair_attempts": 4.0, "executor_repair_ms": 104.56} (Task: pg_008)
- **[lote_id]** Lote E: 20 (Task: pg_009)
- **[solved_sql]** task_sql::pg_009: question=Qual foi o maior valor de faturamento com leite no Lote E em fevereiro de 2026? || sql=SELECT 
  l.name AS lote,
  m.date_record AS data,
  m.value AS valor
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE l.name = 'Lote E'
  AND k.name_kpi = 'Faturamento com Leite'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
ORDER BY m.value DESC, m.date_record DESC
LIMIT 1; (Task: pg_009)
- **[stage_metrics]** task_metrics::pg_009: {"planner_ms": 3849.63, "sql_generator_ms": 4953.65, "executor_repair_llm_ms": 2871.47, "executor_repair_attempts": 4.0, "executor_repair_ms": 11727.85, "executor_empty_accepted": 1.0} (Task: pg_009)
- **[lote_id]** Lote E: 20 (Task: pg_010)
- **[solved_sql]** task_sql::pg_010: question=Qual foi o menor valor de faturamento com leite no Lote E em fevereiro de 2026? || sql=SELECT
  l.name AS lote,
  m.date_record AS data,
  m.value AS valor
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE l.name = 'Lote E'
  AND k.name_kpi = 'Faturamento com Leite'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
ORDER BY m.value ASC, m.date_record DESC
LIMIT 1; (Task: pg_010)
- **[stage_metrics]** task_metrics::pg_010: {"planner_ms": 3877.85, "sql_generator_ms": 5270.58, "executor_repair_llm_ms": 2913.93, "executor_repair_attempts": 4.0, "executor_repair_ms": 11860.59, "executor_empty_accepted": 1.0} (Task: pg_010)
- **[lote_id]** Lote A: 17 (Task: pg_011)
- **[solved_sql]** task_sql::pg_011: question=Quantos registros de volume produzido existem no Lote A em fevereiro de 2026? || sql=SELECT
  COUNT(*) AS registros
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE l.name = 'Lote A'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_011: {"planner_ms": 3803.92, "sql_generator_ms": 2825.59, "executor_repair_ms": 104.28} (Task: pg_011)
- **[lote_id]** Lote C: 19 (Task: pg_012)
- **[solved_sql]** task_sql::pg_012: question=Quantos registros de ingestão existem no Lote C em fevereiro de 2026? || sql=SELECT
  COUNT(*) AS quantidade_registros
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
WHERE l.name = 'Lote C'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_012)
- **[stage_metrics]** task_metrics::pg_012: {"planner_ms": 3113.16, "sql_generator_ms": 3836.44, "executor_repair_ms": 107.4} (Task: pg_012)
- **[lote_id]** Lote A: 17 (Task: pg_013)
- **[lote_id]** Lote B: 18 (Task: pg_013)
- **[lote_id]** Lote C: 19 (Task: pg_013)
- **[solved_sql]** task_sql::pg_013: question=Qual foi a média de ingestão por lote em fevereiro de 2026? || sql=SELECT
  l.name AS lote,
  AVG(m.value) AS valor_medio
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'Ingestão'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_013: {"planner_ms": 3900.05, "sql_generator_ms": 6194.27, "executor_repair_llm_ms": 2552.16, "executor_repair_attempts": 4.0, "executor_repair_ms": 10993.06, "executor_empty_accepted": 1.0} (Task: pg_013)
- **[kpi_id]** Producao: 106 (Task: pg_014)
- **[lote_id]** Lote A: 17 (Task: pg_014)
- **[lote_id]** Lote B: 18 (Task: pg_014)
- **[lote_id]** Lote C: 19 (Task: pg_014)
- **[solved_sql]** task_sql::pg_014: question=Qual foi o total de volume produzido por lote em fevereiro de 2026? || sql=SELECT 
  m.lote_id, 
  SUM(m.value) AS total_volume
FROM public.measure m
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'Volume Produzido'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY m.lote_id; (Task: pg_014)
- **[stage_metrics]** task_metrics::pg_014: {"planner_ms": 3690.5, "sql_generator_ms": 6500.18, "executor_repair_llm_ms": 1993.88, "executor_repair_attempts": 4.0, "executor_repair_ms": 8401.69, "executor_empty_accepted": 1.0} (Task: pg_014)
- **[lote_id]** Lote A: 17 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Mostre os valores diários de volume produzido no Lote A entre 1 e 7 de janeiro de 2026. || sql=SELECT *
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote A'
  AND k.name_kpi = 'Producao'
  AND m.date_record BETWEEN DATE '2026-01-01' AND DATE '2026-01-07'
LIMIT 5; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 4626.23, "sql_generator_ms": 5081.13, "executor_repair_llm_ms": 2001.76, "executor_repair_attempts": 4.0, "executor_repair_ms": 122.18} (Task: pg_001)
- **[lote_id]** Lote B: 18 (Task: pg_002)
- **[solved_sql]** task_sql::pg_002: question=Mostre os valores diários de volume produzido no Lote B entre 1 e 7 de janeiro de 2026. || sql=SELECT * FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote B'
  AND k.name_kpi = 'Producao'
  AND m.date_record BETWEEN DATE '2026-01-01' AND DATE '2026-01-07'
LIMIT 5; (Task: pg_002)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 4133.85, "sql_generator_ms": 6142.27, "executor_repair_llm_ms": 1895.81, "executor_repair_attempts": 4.0, "executor_repair_ms": 124.52} (Task: pg_002)
- **[kpi_id]** Producao: 104 (Task: pg_015)
- **[lote_id]** Lote A: 17 (Task: pg_015)
- **[lote_id]** Lote B: 18 (Task: pg_015)
- **[lote_id]** Lote C: 19 (Task: pg_015)
- **[solved_sql]** task_sql::pg_015: question=Qual foi o valor mais recente de volume produzido de cada lote? || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.date_record AS data,
  m.value AS valor
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'volume_produzido'
ORDER BY l.id, m.date_record DESC; (Task: pg_015)
- **[stage_metrics]** task_metrics::pg_015: {"planner_ms": 2743.23, "sql_generator_ms": 6363.97, "executor_repair_llm_ms": 1886.3, "executor_repair_attempts": 4.0, "executor_repair_ms": 7689.17, "executor_empty_accepted": 1.0} (Task: pg_015)
- **[id_kpi_mea]** Ingestão: 105 (Task: pg_016)
- **[solved_sql]** task_sql::pg_016: question=Qual foi o valor mais recente de ingestão de cada lote? || sql=WITH ranked_measure AS (
  SELECT
    l.name AS lote,
    m.date_record AS data,
    m.value AS valor,
    ROW_NUMBER() OVER (PARTITION BY l.id ORDER BY m.date_record DESC) as rn
  FROM public.measure m
  JOIN public.lote l ON l.id = m.lote_id
)
SELECT
  lote,
  data,
  valor
FROM ranked_measure
WHERE rn = 1
ORDER BY lote; (Task: pg_016)
- **[stage_metrics]** task_metrics::pg_016: {"planner_ms": 1609.64, "sql_generator_ms": 5658.2, "executor_repair_ms": 113.83} (Task: pg_016)
- **[lote_id]** Lote A: 17 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Mostre os valores diários de volume produzido no Lote A entre 1 e 7 de janeiro de 2026. || sql=SELECT * FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote A'
  AND k.name_kpi = 'Producao'
  AND m.date_record BETWEEN DATE '2026-01-01' AND DATE '2026-01-07'
LIMIT 5; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 3985.52, "sql_generator_ms": 8761.63, "executor_repair_llm_ms": 2550.19, "executor_repair_attempts": 4.0, "executor_repair_ms": 109.25} (Task: pg_001)
- **[lote_id]** Lote B: 18 (Task: pg_002)
- **[solved_sql]** task_sql::pg_002: question=Mostre os valores diários de volume produzido no Lote B entre 1 e 7 de janeiro de 2026. || sql=SELECT *
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE l.name = 'Lote B'
  AND k.name_kpi = 'Producao'
  AND m.date_record BETWEEN DATE '2026-01-01' AND DATE '2026-01-07'
LIMIT 5; (Task: pg_002)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 3750.96, "sql_generator_ms": 7615.63, "executor_repair_llm_ms": 2693.84, "executor_repair_attempts": 4.0, "executor_repair_ms": 108.37} (Task: pg_002)
- **[lote_id]** Lote C: 19 (Task: pg_003)
- **[solved_sql]** task_sql::pg_003: question=Mostre os valores diários de ingestão no Lote C entre 1 e 7 de fevereiro de 2026. || sql=SELECT
  m.date_record AS data,
  m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote C'
  AND k.name_kpi = 'Ingestao'
  AND m.date_record BETWEEN DATE '2026-02-01' AND DATE '2026-02-07'
ORDER BY m.date_record; (Task: pg_003)
- **[stage_metrics]** task_metrics::pg_003: {"planner_ms": 4065.99, "sql_generator_ms": 5094.9, "executor_repair_llm_ms": 2877.49, "executor_repair_attempts": 4.0, "executor_repair_ms": 11737.7, "executor_empty_accepted": 1.0} (Task: pg_003)
- **[lote_id]** Lote E: 20 (Task: pg_004)
- **[solved_sql]** task_sql::pg_004: question=Mostre os valores diários de ingestão no Lote E entre 1 e 7 de fevereiro de 2026. || sql=SELECT m.date_record AS data, m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote E'
  AND k.name_kpi = 'Ingestao'
  AND m.date_record BETWEEN DATE '2026-02-01' AND DATE '2026-02-07'
ORDER BY m.date_record
LIMIT 5; (Task: pg_004)
- **[stage_metrics]** task_metrics::pg_004: {"planner_ms": 3970.72, "sql_generator_ms": 5520.48, "executor_repair_llm_ms": 2858.44, "executor_repair_attempts": 4.0, "executor_repair_ms": 11730.8, "executor_empty_accepted": 1.0} (Task: pg_004)
- **[lote_id]** Lote A: 17 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Mostre os valores diários de volume produzido no Lote A entre 1 e 7 de janeiro de 2026. || sql=SELECT * FROM measure LIMIT 5; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 4059.78, "sql_generator_ms": 5408.8, "executor_repair_llm_ms": 2648.8, "executor_repair_attempts": 4.0, "executor_repair_ms": 114.84} (Task: pg_001)
- **[lote_id]** Lote B: 18 (Task: pg_002)
- **[solved_sql]** task_sql::pg_002: question=Mostre os valores diários de volume produzido no Lote B entre 1 e 7 de janeiro de 2026. || sql=SELECT
  m.date_record AS data,
  m.value AS valor
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE l.name = 'Lote B'
  AND k.name_kpi = 'Producao'
  AND m.date_record BETWEEN DATE '2026-01-01' AND DATE '2026-01-07'
ORDER BY m.date_record; (Task: pg_002)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 3896.77, "sql_generator_ms": 4773.61, "executor_repair_ms": 113.22} (Task: pg_002)
- **[lote_id]** Lote A: 17 (Task: pg_001)
- **[kpi_id]** Producao: 104 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Mostre os valores diários de volume produzido no Lote A entre 1 e 7 de janeiro de 2026. || sql=SELECT *
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote A'
  AND k.name_kpi = 'Producao'
  AND m.date_record BETWEEN DATE '2026-01-01' AND DATE '2026-01-07'
LIMIT 5; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 4032.48, "sql_generator_ms": 4978.81, "executor_repair_llm_ms": 2775.97, "executor_repair_attempts": 4.0, "executor_repair_ms": 107.87} (Task: pg_001)
- **[lote_id]** Lote B: 18 (Task: pg_002)
- **[solved_sql]** task_sql::pg_002: question=Mostre os valores diários de volume produzido no Lote B entre 1 e 7 de janeiro de 2026. || sql=SELECT
  m.date_record AS data,
  m.value AS valor
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE l.name = 'Lote B'
  AND k.name_kpi = 'Producao'
  AND m.date_record BETWEEN DATE '2026-01-01' AND DATE '2026-01-07'
ORDER BY m.date_record; (Task: pg_002)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 4338.74, "sql_generator_ms": 4090.34, "executor_repair_ms": 112.87} (Task: pg_002)
- **[lote_id]** Lote C: 19 (Task: pg_003)
- **[solved_sql]** task_sql::pg_003: question=Mostre os valores diários de ingestão no Lote C entre 1 e 7 de fevereiro de 2026. || sql=SELECT *
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote C'
  AND k.name_kpi = 'Ingestao'
  AND m.date_record BETWEEN DATE '2026-02-01' AND DATE '2026-02-07'
LIMIT 5; (Task: pg_003)
- **[stage_metrics]** task_metrics::pg_003: {"planner_ms": 2954.07, "sql_generator_ms": 7138.44, "executor_repair_llm_ms": 2327.29, "executor_repair_attempts": 4.0, "executor_repair_ms": 10322.99, "executor_empty_accepted": 1.0} (Task: pg_003)
- **[lote_id]** Lote E: 20 (Task: pg_004)
- **[solved_sql]** task_sql::pg_004: question=Mostre os valores diários de ingestão no Lote E entre 1 e 7 de fevereiro de 2026. || sql=SELECT
  m.date_record AS data,
  m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote E'
  AND k.name_kpi = 'Producao'
  AND m.date_record BETWEEN DATE '2026-02-01' AND DATE '2026-02-07'
ORDER BY m.date_record; (Task: pg_004)
- **[stage_metrics]** task_metrics::pg_004: {"planner_ms": 2827.17, "sql_generator_ms": 4310.53, "executor_repair_llm_ms": 3003.15, "executor_repair_attempts": 4.0, "executor_repair_ms": 108.05} (Task: pg_004)
- **[kpi_id]** Producao: 104 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Mostre a produção total da fazenda Parousia em 2026. || sql=SELECT
  SUM(m.value) AS producao_total
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 4402.64, "sql_generator_ms": 2419.38, "executor_repair_ms": 120.87} (Task: pg_001)
- **[kpi_id]** Producao: 104 (Task: pg_002)
- **[solved_sql]** task_sql::pg_002: question=Mostre a produção total da fazenda Parousia em janeiro de 2026. || sql=SELECT
  SUM(m.value) AS total_producao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'; (Task: pg_002)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 4450.99, "sql_generator_ms": 5647.24, "executor_repair_ms": 111.57} (Task: pg_002)
- **[kpi_id]** Producao: 104 (Task: pg_003)
- **[farm_id]** Parousia: 1 (Task: pg_003)
- **[solved_sql]** task_sql::pg_003: question=Mostre a media de producao por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT
  l.name AS lote,
  AVG(m.value) AS media_producao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_003)
- **[stage_metrics]** task_metrics::pg_003: {"planner_ms": 5070.37, "sql_generator_ms": 2728.5, "executor_repair_ms": 113.55} (Task: pg_003)
- **[farm_id]** Parousia: 1 (Task: pg_004)
- **[kpi_id]** Producao: 104 (Task: pg_004)
- **[solved_sql]** task_sql::pg_004: question=Mostre a producao mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.date_record AS data,
  m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
ORDER BY l.id, m.date_record DESC; (Task: pg_004)
- **[stage_metrics]** task_metrics::pg_004: {"planner_ms": 2699.86, "sql_generator_ms": 7121.49, "executor_repair_ms": 118.2} (Task: pg_004)
- **[lote_id]** Lote A: 17 (Task: pg_005)
- **[solved_sql]** task_sql::pg_005: question=Qual foi a média de volume produzido no Lote A em fevereiro de 2026? || sql=SELECT *
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote A'
  AND k.name_kpi = 'Volume Produzido'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
LIMIT 5; (Task: pg_005)
- **[stage_metrics]** task_metrics::pg_005: {"planner_ms": 2848.72, "sql_generator_ms": 6242.43, "executor_repair_llm_ms": 3379.93, "executor_repair_attempts": 4.0, "executor_repair_ms": 13095.47, "executor_empty_accepted": 1.0} (Task: pg_005)
- **[kpi_id]** Producao: 104 (Task: pg_005)
- **[farm_id]** Parousia: 1 (Task: pg_005)
- **[solved_sql]** task_sql::pg_005: question=Mostre a produção total da fazenda Parousia em fevereiro de 2026. || sql=SELECT
  SUM(m.value) AS producao_total
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_005)
- **[stage_metrics]** task_metrics::pg_005: {"planner_ms": 4383.92, "sql_generator_ms": 2409.15, "executor_repair_ms": 111.51} (Task: pg_005)
- **[farm_id]** Parousia: 1 (Task: pg_006)
- **[lote_id]** Lote A: 17 (Task: pg_006)
- **[solved_sql]** task_sql::pg_006: question=Qual lote teve a maior media de consumo_medio na fazenda Parousia em fevereiro de 2026? || sql=SELECT * FROM kpi WHERE name_kpi = 'consumo_medio'; (Task: pg_006)
- **[stage_metrics]** task_metrics::pg_006: {"planner_ms": 5699.47, "sql_generator_ms": 4471.73, "executor_repair_ms": 110.12} (Task: pg_006)
- **[KPI]** Feed Cost: custo médio diário em R$ com alimentação para cada animal (Task: pg_007)
- **[farm_id]** Parousia: 1 (Task: pg_007)
- **[date_range]** Janeiro de 2026: DATE '2026-01-01' AND DATE '2026-02-01' (Task: pg_007)
- **[solved_sql]** task_sql::pg_007: question=Mostre a media de Feed Cost por lote na fazenda Parousia em janeiro de 2026. || sql=SELECT
  l.name AS lote,
  AVG(m.value) AS media_feed_cost
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Cost'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_007)
- **[stage_metrics]** task_metrics::pg_007: {"planner_ms": 4542.79, "sql_generator_ms": 2477.46, "executor_repair_ms": 121.42} (Task: pg_007)
- **[farm_id]** Parousia: 1 (Task: pg_008)
- **[lote_id]** Lote D: 20 (Task: pg_008)
- **[solved_sql]** task_sql::pg_008: question=Mostre o DEL mais recente do lote D da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  m.value AS metric,
  m.date_record AS data
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote D'
  AND k.name_kpi = 'DEL'
ORDER BY l.id, m.date_record DESC; (Task: pg_008)
- **[stage_metrics]** task_metrics::pg_008: {"planner_ms": 3830.0, "sql_generator_ms": 3963.56, "executor_repair_ms": 116.64} (Task: pg_008)
- **[KPI]** Feed Efficiency: Eficiência alimentar. Relação entre a energia corrigida presente no leite e consumo de alimento (kg energia corrigida no leite / kg matéria seca) (Task: pg_009)
- **[farm_id]** Parousia: 1 (Task: pg_009)
- **[date_range]** Fevereiro de 2026: DATE '2026-02-01' AND DATE '2026-03-01' (Task: pg_009)
- **[solved_sql]** task_sql::pg_009: question=Mostre a media de Feed Efficiency por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT
  l.name AS lote,
  AVG(m.value) AS media_feed_efficiency
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Efficiency'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_009)
- **[stage_metrics]** task_metrics::pg_009: {"planner_ms": 5175.29, "sql_generator_ms": 4406.18, "executor_repair_ms": 120.81} (Task: pg_009)
- **[kpi_id]** Marmitas: 107 (Task: pg_010)
- **[farm_id]** Parousia: 1 (Task: pg_010)
- **[lote_id]** Lote C: 19 (Task: pg_010)
- **[solved_sql]** task_sql::pg_010: question=Mostre o total de Marmitas do lote C da fazenda Parousia em janeiro e fevereiro de 2026. || sql=SELECT
  SUM(m.value) AS total_marmitas
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote C'
  AND k.name_kpi = 'Marmitas'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_010)
- **[stage_metrics]** task_metrics::pg_010: {"planner_ms": 4635.76, "sql_generator_ms": 2499.7, "executor_repair_ms": 111.47} (Task: pg_010)
- **[lote_id]** Lote B: 18 (Task: pg_006)
- **[solved_sql]** task_sql::pg_006: question=Qual foi a média de volume produzido no Lote B em fevereiro de 2026? || sql=SELECT * FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote B'
  AND k.name_kpi = 'Volume Produzido'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
LIMIT 5; (Task: pg_006)
- **[stage_metrics]** task_metrics::pg_006: {"planner_ms": 5030.18, "sql_generator_ms": 4886.13, "executor_repair_llm_ms": 2485.86, "executor_repair_attempts": 4.0, "executor_repair_ms": 12402.91, "executor_empty_accepted": 1.0} (Task: pg_006)
- **[KPI]** preco_leite: 106 (Task: pg_011)
- **[farm_id]** Parousia: 1 (Task: pg_011)
- **[solved_sql]** task_sql::pg_011: question=Mostre o preco_leite mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.date_record AS data,
  m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'preco_leite'
ORDER BY l.id, m.date_record DESC; (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_011: {"planner_ms": 3644.26, "sql_generator_ms": 5679.73, "executor_repair_ms": 108.55} (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_012: {"planner_ms": 2770.83, "sql_generator_ms": 7505.44, "executor_repair_llm_ms": 3053.0, "executor_repair_attempts": 2.0, "executor_repair_ms": 8832.21} (Task: pg_012)
- **[lote_id]** Lote A: 17 (Task: pg_007)
- **[kpi_id]** Volume Produzido: 104 (Task: pg_007)
- **[solved_sql]** task_sql::pg_007: question=Qual foi o total de volume produzido no Lote A em fevereiro de 2026? || sql=SELECT 
  m.value, 
  l.name AS lote_name, 
  k.name_kpi AS kpi_name, 
  f.name AS farm_name, 
  m.date_record
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote A'
  AND k.name_kpi = 'Volume Produzido'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
LIMIT 5; (Task: pg_007)
- **[stage_metrics]** task_metrics::pg_007: {"planner_ms": 4366.83, "sql_generator_ms": 8845.73, "executor_repair_llm_ms": 4183.66, "executor_repair_attempts": 4.0, "executor_repair_ms": 13714.27, "executor_empty_accepted": 1.0} (Task: pg_007)
- **[kpi_id]** fat: 104 (Task: pg_013)
- **[kpi_id]** pro: 105 (Task: pg_013)
- **[farm_id]** Parousia: 1 (Task: pg_013)
- **[solved_sql]** task_sql::pg_013: question=Mostre as medias de gordura (fat) e proteina (pro) por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT
  l.name AS lote,
  m.date_record AS data,
  AVG(m.value) AS media_gordura_proteina
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi IN ('fat', 'pro')
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name, m.date_record
ORDER BY l.name, m.date_record; (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_013: {"planner_ms": 5720.68, "sql_generator_ms": 6003.17, "executor_repair_ms": 117.41} (Task: pg_013)
- **[lote_id]** Lote C: 19 (Task: pg_008)
- **[solved_sql]** task_sql::pg_008: question=Qual foi o total de ingestão no Lote C em fevereiro de 2026? || sql=SELECT
  SUM(m.value) AS total_ingestao
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
WHERE l.name = 'Lote C'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_008)
- **[stage_metrics]** task_metrics::pg_008: {"planner_ms": 3786.16, "sql_generator_ms": 3085.46, "executor_repair_ms": 111.66} (Task: pg_008)
- **[KPI]** Total Feed Cost: Feed Cost (Task: pg_014)
- **[farm_id]** Parousia: 1 (Task: pg_014)
- **[solved_sql]** task_sql::pg_014: question=Liste os 3 maiores valores de Total Feed Cost da fazenda Parousia em fevereiro de 2026. || sql=SELECT
  m.date_record AS data,
  f.name AS fazenda,
  l.name AS lote,
  m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Total Feed Cost'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
ORDER BY m.value DESC
LIMIT 3; (Task: pg_014)
- **[stage_metrics]** task_metrics::pg_014: {"planner_ms": 3776.31, "sql_generator_ms": 2959.33, "executor_repair_llm_ms": 2796.82, "executor_repair_attempts": 2.0, "executor_repair_ms": 113.65} (Task: pg_014)
- **[lote_id]** Lote A: 17 (Task: pg_015)
- **[lote_id]** Lote B: 18 (Task: pg_015)
- **[solved_sql]** task_sql::pg_015: question=Qual a diferenca da producao total entre Lote A e Lote B na fazenda Parousia em fevereiro de 2026 (A menos B)? || sql=WITH lote_producao AS (
  SELECT 
    l.name AS lote_name, 
    SUM(m.value) AS total_producao
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.lote l ON l.id = m.lote_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  WHERE f.name = 'Parousia'
    AND k.name_kpi = 'Producao'
    AND m.date_record >= DATE '2026-02-01'
    AND m.date_record < DATE '2026-03-01'
  GROUP BY l.name
)
SELECT 
  (SELECT total_producao FROM lote_producao WHERE lote_name = 'Lote A') - 
  (SELECT total_producao FROM lote_producao WHERE lote_name = 'Lote B') AS diferenca_producao; (Task: pg_015)
- **[stage_metrics]** task_metrics::pg_015: {"planner_ms": 5257.85, "sql_generator_ms": 8399.56, "executor_repair_ms": 112.29} (Task: pg_015)
- **[kpi_id]** Producao: 104 (Task: pg_016)
- **[farm_id]** Parousia: 1 (Task: pg_016)
- **[solved_sql]** task_sql::pg_016: question=Quantas medicoes de Producao existem por lote na fazenda Parousia? || sql=SELECT
  l.name AS lote,
  COUNT(m.id) AS quantidade_medicoes
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
GROUP BY l.name
ORDER BY l.name; (Task: pg_016)
- **[stage_metrics]** task_metrics::pg_016: {"planner_ms": 3518.32, "sql_generator_ms": 2581.35, "executor_repair_ms": 118.96} (Task: pg_016)
- **[KPI]** gordura: fat (Task: pg_017)
- **[KPI]** proteina: pro (Task: pg_017)
- **[KPI]** preco: preco_leite (Task: pg_017)
- **[solved_sql]** task_sql::pg_017: question=Mostre o valor mais recente dos atributos gordura, proteina e preco da tabela dado_complementar. || sql=SELECT DISTINCT ON (dc.atributo)
  dc.atributo,
  dc.value,
  dc.data_ref
FROM public.dado_complementar dc
WHERE dc.atributo IN ('gordura', 'proteina', 'preco')
ORDER BY dc.atributo, dc.data_ref DESC; (Task: pg_017)
- **[stage_metrics]** task_metrics::pg_017: {"planner_ms": 4077.18, "sql_generator_ms": 3210.28, "executor_repair_ms": 106.61} (Task: pg_017)
- **[farm_id]** Parousia: 1 (Task: pg_018)
- **[kpi_id]** Producao: 104 (Task: pg_018)
- **[solved_sql]** task_sql::pg_018: question=Mostre a soma mensal de Producao da fazenda Parousia. || sql=SELECT 
  DATE_TRUNC('month', m.date_record)::date AS mes,
  SUM(m.value) AS soma_producao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
GROUP BY mes
ORDER BY mes; (Task: pg_018)
- **[stage_metrics]** task_metrics::pg_018: {"planner_ms": 4550.18, "sql_generator_ms": 2473.79, "executor_repair_ms": 122.95} (Task: pg_018)
- **[lote_id]** Lote E: 20 (Task: pg_009)
- **[KPI]** preco_leite: 106 (Task: pg_009)
- **[solved_sql]** task_sql::pg_009: question=Qual foi o maior valor de faturamento com leite no Lote E em fevereiro de 2026? || sql=SELECT * FROM measure m
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE l.name = 'Lote E'
  AND k.name_kpi = 'Faturamento com Leite'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
LIMIT 5; (Task: pg_009)
- **[stage_metrics]** task_metrics::pg_009: {"planner_ms": 3308.36, "sql_generator_ms": 4030.17, "executor_repair_llm_ms": 2447.61, "executor_repair_attempts": 4.0, "executor_repair_ms": 11958.6, "executor_empty_accepted": 1.0} (Task: pg_009)
- **[kpi_id]** Producao: 104 (Task: pg_019)
- **[lote_id]** Lote A: 17 (Task: pg_019)
- **[lote_id]** Lote B: 18 (Task: pg_019)
- **[solved_sql]** task_sql::pg_019: question=Pela view mensal, mostre a soma de Producao por lote em fevereiro de 2026. || sql=SELECT
  l.name AS lote,
  DATE_TRUNC('month', m.date_record)::date AS mes,
  SUM(m.value) AS soma_producao
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name, mes
ORDER BY l.name, mes; (Task: pg_019)
- **[stage_metrics]** task_metrics::pg_019: {"planner_ms": 3194.58, "sql_generator_ms": 2719.36, "executor_repair_llm_ms": 2365.32, "executor_repair_attempts": 2.0, "executor_repair_ms": 111.58} (Task: pg_019)
- **[kpi_id]** Producao: 104 (Task: pg_020)
- **[farm_id]** Parousia: 1 (Task: pg_020)
- **[solved_sql]** task_sql::pg_020: question=Pela view enriquecida, mostre a media de quality_score de Producao por lote na fazenda Parousia entre janeiro e fevereiro de 2026. || sql=SELECT 
  m.date_record AS data,
  m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record BETWEEN DATE '2026-01-01' AND DATE '2026-03-01'
LIMIT 5; (Task: pg_020)
- **[stage_metrics]** task_metrics::pg_020: {"planner_ms": 3192.82, "sql_generator_ms": 7992.17, "executor_repair_ms": 126.81} (Task: pg_020)
- **[lote_id]** Lote E: 20 (Task: pg_010)
- **[KPI]** preco_leite: 106 (Task: pg_010)
- **[solved_sql]** task_sql::pg_010: question=Qual foi o menor valor de faturamento com leite no Lote E em fevereiro de 2026? || sql=SELECT
  MIN(m.value) AS menor_valor
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE l.name = 'Lote E'
  AND k.name_kpi = 'Faturamento com Leite'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_010)
- **[stage_metrics]** task_metrics::pg_010: {"planner_ms": 3788.7, "sql_generator_ms": 5097.42, "executor_repair_llm_ms": 2445.86, "executor_repair_attempts": 4.0, "executor_repair_ms": 11210.98, "executor_empty_accepted": 1.0} (Task: pg_010)
- **[lote_id]** Lote A: 17 (Task: pg_011)
- **[solved_sql]** task_sql::pg_011: question=Quantos registros de volume produzido existem no Lote A em fevereiro de 2026? || sql=SELECT * FROM measure LIMIT 5; (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_011: {"planner_ms": 4224.63, "sql_generator_ms": 2239.29, "executor_repair_ms": 114.21} (Task: pg_011)
- **[lote_id]** Lote C: 19 (Task: pg_012)
- **[solved_sql]** task_sql::pg_012: question=Quantos registros de ingestão existem no Lote C em fevereiro de 2026? || sql=SELECT
  COUNT(*) AS quantidade_registros
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
WHERE l.name = 'Lote C'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_012)
- **[stage_metrics]** task_metrics::pg_012: {"planner_ms": 3756.5, "sql_generator_ms": 3225.44, "executor_repair_ms": 112.83} (Task: pg_012)
- **[lote_id]** Lote A: 17 (Task: pg_013)
- **[lote_id]** Lote B: 18 (Task: pg_013)
- **[lote_id]** Lote C: 19 (Task: pg_013)
- **[solved_sql]** task_sql::pg_013: question=Qual foi a média de ingestão por lote em fevereiro de 2026? || sql=SELECT 
  AVG(m.value) AS media_ingestao,
  l.name AS lote
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'Ingestão'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_013: {"planner_ms": 4996.56, "sql_generator_ms": 6517.47, "executor_repair_llm_ms": 2519.49, "executor_repair_attempts": 4.0, "executor_repair_ms": 10711.72, "executor_empty_accepted": 1.0} (Task: pg_013)
- **[kpi_id]** Producao: 104 (Task: pg_014)
- **[lote_id]** Lote A: 17 (Task: pg_014)
- **[lote_id]** Lote B: 18 (Task: pg_014)
- **[lote_id]** Lote C: 19 (Task: pg_014)
- **[solved_sql]** task_sql::pg_014: question=Qual foi o total de volume produzido por lote em fevereiro de 2026? || sql=SELECT 
  l.name AS lote,
  SUM(m.value) AS total_volume
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'Volume Produzido'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY total_volume DESC; (Task: pg_014)
- **[stage_metrics]** task_metrics::pg_014: {"planner_ms": 2886.23, "sql_generator_ms": 4939.0, "executor_repair_llm_ms": 1752.79, "executor_repair_attempts": 4.0, "executor_repair_ms": 7831.84, "executor_empty_accepted": 1.0} (Task: pg_014)
- **[kpi_id]** Producao: 104 (Task: pg_015)
- **[lote_id]** Lote A: 17 (Task: pg_015)
- **[lote_id]** Lote B: 18 (Task: pg_015)
- **[lote_id]** Lote C: 19 (Task: pg_015)
- **[solved_sql]** task_sql::pg_015: question=Qual foi o valor mais recente de volume produzido de cada lote? || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.date_record AS data,
  m.value AS valor
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'volume_produzido'
ORDER BY l.id, m.date_record DESC; (Task: pg_015)
- **[stage_metrics]** task_metrics::pg_015: {"planner_ms": 5913.74, "sql_generator_ms": 3787.6, "executor_repair_llm_ms": 2068.49, "executor_repair_attempts": 4.0, "executor_repair_ms": 8370.2, "executor_empty_accepted": 1.0} (Task: pg_015)
- **[kpi_id]** Producao: 104 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Mostre a produção total da fazenda Parousia em 2026. || sql=SELECT
  SUM(m.value) AS total_producao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND EXTRACT(YEAR FROM m.date_record) = 2026; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 3508.3, "sql_generator_ms": 4292.58, "executor_repair_ms": 109.3} (Task: pg_001)
- **[kpi_id]** Producao: 104 (Task: pg_002)
- **[solved_sql]** task_sql::pg_002: question=Mostre a produção total da fazenda Parousia em janeiro de 2026. || sql=SELECT
  SUM(m.value) AS total_producao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'; (Task: pg_002)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 3865.52, "sql_generator_ms": 4682.44, "executor_repair_ms": 113.44} (Task: pg_002)
- **[kpi_id]** Producao: 104 (Task: pg_003)
- **[farm_id]** Parousia: 1 (Task: pg_003)
- **[solved_sql]** task_sql::pg_003: question=Mostre a media de producao por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT
  l.name AS lote,
  AVG(m.value) AS media_producao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_003)
- **[stage_metrics]** task_metrics::pg_003: {"planner_ms": 4392.74, "sql_generator_ms": 3134.52, "executor_repair_ms": 103.46} (Task: pg_003)
- **[farm_id]** Parousia: 1 (Task: pg_004)
- **[kpi_id]** Producao: 104 (Task: pg_004)
- **[solved_sql]** task_sql::pg_004: question=Mostre a producao mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.date_record AS data,
  m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
ORDER BY l.id, m.date_record DESC; (Task: pg_004)
- **[stage_metrics]** task_metrics::pg_004: {"planner_ms": 3604.51, "sql_generator_ms": 4730.58, "executor_repair_ms": 110.46} (Task: pg_004)
- **[kpi_id]** Producao: 104 (Task: pg_005)
- **[farm_id]** Parousia: 1 (Task: pg_005)
- **[solved_sql]** task_sql::pg_005: question=Mostre a produção total da fazenda Parousia em fevereiro de 2026. || sql=SELECT
  SUM(m.value) AS total_producao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_005)
- **[stage_metrics]** task_metrics::pg_005: {"planner_ms": 3736.03, "sql_generator_ms": 2820.26, "executor_repair_ms": 108.42} (Task: pg_005)
- **[farm_id]** Parousia: 1 (Task: pg_006)
- **[kpi_id]** consumo_medio: 105 (Task: pg_006)
- **[solved_sql]** task_sql::pg_006: question=Qual lote teve a maior media de consumo_medio na fazenda Parousia em fevereiro de 2026? || sql=SELECT
  l.name AS lote,
  m.date_record AS data,
  m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'consumo_medio'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name, m.date_record, m.value
ORDER BY AVG(m.value) DESC, m.date_record DESC
LIMIT 1; (Task: pg_006)
- **[stage_metrics]** task_metrics::pg_006: {"planner_ms": 4149.52, "sql_generator_ms": 6098.23, "executor_repair_ms": 113.08} (Task: pg_006)
- **[kpi_id]** Feed Cost: 107 (Task: pg_007)
- **[farm_id]** Parousia: 1 (Task: pg_007)
- **[solved_sql]** task_sql::pg_007: question=Mostre a media de Feed Cost por lote na fazenda Parousia em janeiro de 2026. || sql=SELECT
  l.name AS lote,
  AVG(m.value) AS media_feed_cost
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Cost'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_007)
- **[stage_metrics]** task_metrics::pg_007: {"planner_ms": 4359.23, "sql_generator_ms": 3066.85, "executor_repair_ms": 107.16} (Task: pg_007)
- **[farm_id]** Parousia: 1 (Task: pg_008)
- **[lote_id]** Lote D: 4 (Task: pg_008)
- **[solved_sql]** task_sql::pg_008: question=Mostre o DEL mais recente do lote D da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  m.value AS metric,
  m.date_record AS data
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote D'
  AND k.name_kpi = 'DEL'
ORDER BY l.id, m.date_record DESC; (Task: pg_008)
- **[stage_metrics]** task_metrics::pg_008: {"planner_ms": 3710.09, "sql_generator_ms": 2820.16, "executor_repair_ms": 110.64} (Task: pg_008)
- **[kpi_id]** Feed Efficiency: 108 (Task: pg_009)
- **[farm_id]** Parousia: 1 (Task: pg_009)
- **[solved_sql]** task_sql::pg_009: question=Mostre a media de Feed Efficiency por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT
  l.name AS lote,
  AVG(m.value) AS media_feed_efficiency
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Efficiency'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_009)
- **[stage_metrics]** task_metrics::pg_009: {"planner_ms": 4413.55, "sql_generator_ms": 3079.25, "executor_repair_ms": 109.66} (Task: pg_009)
- **[kpi_id]** Marmitas: 107 (Task: pg_010)
- **[farm_id]** Parousia: 1 (Task: pg_010)
- **[lote_id]** Lote C: 19 (Task: pg_010)
- **[solved_sql]** task_sql::pg_010: question=Mostre o total de Marmitas do lote C da fazenda Parousia em janeiro e fevereiro de 2026. || sql=SELECT
  SUM(m.value) AS total_marmitas
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote C'
  AND k.name_kpi = 'Marmitas'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_010)
- **[stage_metrics]** task_metrics::pg_010: {"planner_ms": 4224.49, "sql_generator_ms": 3010.69, "executor_repair_ms": 116.0} (Task: pg_010)
- **[kpi_id]** preco_leite: 106 (Task: pg_011)
- **[farm_id]** Parousia: 1 (Task: pg_011)
- **[solved_sql]** task_sql::pg_011: question=Mostre o preco_leite mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.date_record AS data,
  m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'preco_leite'
ORDER BY l.id, m.date_record DESC; (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_011: {"planner_ms": 3666.41, "sql_generator_ms": 4769.8, "executor_repair_ms": 127.86} (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_012: {"planner_ms": 3586.63, "sql_generator_ms": 5455.28, "executor_repair_llm_ms": 2803.41, "executor_repair_attempts": 2.0, "executor_repair_ms": 5640.72} (Task: pg_012)
- **[kpi_id]** fat: 104 (Task: pg_013)
- **[kpi_id]** pro: 105 (Task: pg_013)
- **[farm_id]** Parousia: 1 (Task: pg_013)
- **[solved_sql]** task_sql::pg_013: question=Mostre as medias de gordura (fat) e proteina (pro) por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT
  l.name AS lote,
  k.name_kpi AS metric,
  AVG(m.value) AS media
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi IN ('fat', 'pro')
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name, k.name_kpi
ORDER BY l.name, k.name_kpi; (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_013: {"planner_ms": 4175.94, "sql_generator_ms": 3240.4, "executor_repair_ms": 111.42} (Task: pg_013)
- **[kpi_id]** Total Feed Cost: 106 (Task: pg_014)
- **[farm_id]** Parousia: 1 (Task: pg_014)
- **[solved_sql]** task_sql::pg_014: question=Liste os 3 maiores valores de Total Feed Cost da fazenda Parousia em fevereiro de 2026. || sql=SELECT
  m.date_record AS data,
  f.name AS fazenda,
  l.name AS lote,
  m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Total Feed Cost'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
ORDER BY m.value DESC
LIMIT 3; (Task: pg_014)
- **[stage_metrics]** task_metrics::pg_014: {"planner_ms": 3651.32, "sql_generator_ms": 3199.19, "executor_repair_llm_ms": 2839.28, "executor_repair_attempts": 2.0, "executor_repair_ms": 103.36} (Task: pg_014)
- **[kpi_id]** Producao: 104 (Task: pg_015)
- **[farm_id]** Parousia: 1 (Task: pg_015)
- **[lote_id]** Lote A: 17 (Task: pg_015)
- **[lote_id]** Lote B: 18 (Task: pg_015)
- **[solved_sql]** task_sql::pg_015: question=Qual a diferenca da producao total entre Lote A e Lote B na fazenda Parousia em fevereiro de 2026 (A menos B)? || sql=WITH total_production AS (
  SELECT 
    l.name AS lote,
    SUM(m.value) AS total_producao
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.lote l ON l.id = m.lote_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  WHERE f.name = 'Parousia'
    AND k.name_kpi = 'Producao'
    AND m.date_record >= DATE '2026-02-01'
    AND m.date_record < DATE '2026-03-01'
  GROUP BY l.name
)
SELECT 
  (SELECT total_producao FROM total_production WHERE lote = 'Lote A') -
  (SELECT total_producao FROM total_production WHERE lote = 'Lote B') AS diferenca_producao; (Task: pg_015)
- **[stage_metrics]** task_metrics::pg_015: {"planner_ms": 4446.31, "sql_generator_ms": 9807.42, "executor_repair_ms": 106.82} (Task: pg_015)
- **[kpi_id]** Producao: 104 (Task: pg_016)
- **[farm_id]** Parousia: 1 (Task: pg_016)
- **[solved_sql]** task_sql::pg_016: question=Quantas medicoes de Producao existem por lote na fazenda Parousia? || sql=SELECT
  l.name AS lote,
  COUNT(m.id) AS quantidade
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
GROUP BY l.name
ORDER BY l.name; (Task: pg_016)
- **[stage_metrics]** task_metrics::pg_016: {"planner_ms": 3715.7, "sql_generator_ms": 4534.32, "executor_repair_ms": 100.8} (Task: pg_016)
- **[dado_complementar]** gordura: 82 (Task: pg_017)
- **[dado_complementar]** proteina: 87 (Task: pg_017)
- **[dado_complementar]** preco: 92 (Task: pg_017)
- **[solved_sql]** task_sql::pg_017: question=Mostre o valor mais recente dos atributos gordura, proteina e preco da tabela dado_complementar. || sql=SELECT DISTINCT ON (dc.atributo)
  dc.atributo,
  dc.value,
  dc.data_ref
FROM public.dado_complementar dc
WHERE dc.atributo IN ('gordura', 'proteina', 'preco')
ORDER BY dc.atributo, dc.data_ref DESC; (Task: pg_017)
- **[stage_metrics]** task_metrics::pg_017: {"planner_ms": 3198.03, "sql_generator_ms": 2470.57, "executor_repair_ms": 111.34} (Task: pg_017)
- **[farm_id]** Parousia: 1 (Task: pg_018)
- **[kpi_id]** Producao: 104 (Task: pg_018)
- **[solved_sql]** task_sql::pg_018: question=Mostre a soma mensal de Producao da fazenda Parousia. || sql=SELECT 
  DATE_TRUNC('month', m.date_record)::date AS mes,
  SUM(m.value) AS soma_producao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
GROUP BY mes
ORDER BY mes; (Task: pg_018)
- **[stage_metrics]** task_metrics::pg_018: {"planner_ms": 3847.41, "sql_generator_ms": 2706.25, "executor_repair_ms": 112.91} (Task: pg_018)
- **[kpi_id]** Producao: 104 (Task: pg_019)
- **[solved_sql]** task_sql::pg_019: question=Pela view mensal, mostre a soma de Producao por lote em fevereiro de 2026. || sql=SELECT 
    l.name AS lote,
    DATE_TRUNC('month', m.date_record)::date AS mes,
    SUM(m.value) AS soma_producao
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name, mes
ORDER BY mes; (Task: pg_019)
- **[stage_metrics]** task_metrics::pg_019: {"planner_ms": 4131.76, "sql_generator_ms": 4678.21, "executor_repair_llm_ms": 2873.87, "executor_repair_attempts": 2.0, "executor_repair_ms": 117.21} (Task: pg_019)
- **[kpi_id]** Producao: 104 (Task: pg_020)
- **[farm_id]** Parousia: 1 (Task: pg_020)
- **[solved_sql]** task_sql::pg_020: question=Pela view enriquecida, mostre a media de quality_score de Producao por lote na fazenda Parousia entre janeiro e fevereiro de 2026. || sql=SELECT
  l.name AS lote,
  AVG(m.value) AS media_quality_score
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_020)
- **[stage_metrics]** task_metrics::pg_020: {"planner_ms": 4312.74, "sql_generator_ms": 5780.8, "executor_repair_ms": 118.02} (Task: pg_020)
- **[farm_id]** Parousia: 1 (Task: pg_001)
- **[kpi_id]** Producao: 104 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Mostre a produção total da fazenda Parousia em 2026. || sql=SELECT SUM(m.value) AS producao_total_2026
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 3848.43, "sql_generator_ms": 4910.76, "executor_repair_llm_ms": 3368.42, "executor_repair_attempts": 2.0, "executor_repair_ms": 106.1} (Task: pg_001)
- **[kpi_id]** Producao: 104 (Task: pg_002)
- **[farm_id]** Parousia: 1 (Task: pg_002)
- **[solved_sql]** task_sql::pg_002: question=Mostre a produção total da fazenda Parousia em janeiro de 2026. || sql=SELECT SUM(m.value) AS total_producao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'; (Task: pg_002)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 3784.14, "sql_generator_ms": 2838.76, "executor_repair_ms": 112.61} (Task: pg_002)
- **[farm_id]** Parousia: 1 (Task: pg_003)
- **[kpi_id]** Producao: 104 (Task: pg_003)
- **[solved_sql]** task_sql::pg_003: question=Mostre a media de producao por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote, AVG(m.value) AS media_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_003)
- **[stage_metrics]** task_metrics::pg_003: {"planner_ms": 4519.26, "sql_generator_ms": 4814.5, "executor_repair_ms": 126.9} (Task: pg_003)
- **[kpi_id]** Producao: 104 (Task: pg_004)
- **[farm_id]** Parousia: 1 (Task: pg_004)
- **[solved_sql]** task_sql::pg_004: question=Mostre a producao mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS producao_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
ORDER BY l.id, m.date_record DESC; (Task: pg_004)
- **[stage_metrics]** task_metrics::pg_004: {"planner_ms": 3492.17, "sql_generator_ms": 2863.18, "executor_repair_ms": 117.01} (Task: pg_004)
- **[farm_id]** Parousia: 1 (Task: pg_005)
- **[kpi_id]** Producao: 104 (Task: pg_005)
- **[solved_sql]** task_sql::pg_005: question=Mostre a produção total da fazenda Parousia em fevereiro de 2026. || sql=SELECT SUM(m.value) AS producao_total
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_005)
- **[stage_metrics]** task_metrics::pg_005: {"planner_ms": 3731.26, "sql_generator_ms": 2795.88, "executor_repair_ms": 123.22} (Task: pg_005)
- **[farm_id]** Parousia: 1 (Task: pg_006)
- **[kpi_id]** consumo_medio: 107 (Task: pg_006)
- **[solved_sql]** task_sql::pg_006: question=Qual lote teve a maior media de consumo_medio na fazenda Parousia em fevereiro de 2026? || sql=SELECT m.value, f.name AS farm_name, k.name_kpi, l.name AS lote_name, m.date_record
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'consumo_medio'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
LIMIT 5; (Task: pg_006)
- **[stage_metrics]** task_metrics::pg_006: {"planner_ms": 4359.05, "sql_generator_ms": 5276.69, "executor_repair_ms": 116.16} (Task: pg_006)
- **[id_kpi_mea]** Feed Cost: 118 (Task: pg_007)
- **[farm_id]** Parousia: 1 (Task: pg_007)
- **[solved_sql]** task_sql::pg_007: question=Mostre a media de Feed Cost por lote na fazenda Parousia em janeiro de 2026. || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_feed_cost
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Cost'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
GROUP BY l.name
ORDER BY media_feed_cost; (Task: pg_007)
- **[stage_metrics]** task_metrics::pg_007: {"planner_ms": 4247.47, "sql_generator_ms": 3085.83, "executor_repair_ms": 115.14} (Task: pg_007)
- **[farm_id]** Parousia: 1 (Task: pg_008)
- **[lote_id]** Lote D: 20 (Task: pg_008)
- **[solved_sql]** task_sql::pg_008: question=Mostre o DEL mais recente do lote D da fazenda Parousia. || sql=SELECT m.value AS del_mais_recente,
       m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote D'
  AND k.name_kpi = 'DEL'
ORDER BY m.date_record DESC
LIMIT 1; (Task: pg_008)
- **[stage_metrics]** task_metrics::pg_008: {"planner_ms": 3689.9, "sql_generator_ms": 2790.23, "executor_repair_ms": 103.78} (Task: pg_008)
- **[id_kpi_mea]** Feed Efficiency: 118 (Task: pg_009)
- **[solved_sql]** task_sql::pg_009: question=Mostre a media de Feed Efficiency por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote, AVG(m.value) AS media_feed_efficiency
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Efficiency'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_009)
- **[stage_metrics]** task_metrics::pg_009: {"planner_ms": 4202.07, "sql_generator_ms": 4789.79, "executor_repair_ms": 108.25} (Task: pg_009)
- **[id_kpi_mea]** Marmitas: 117 (Task: pg_010)
- **[farm_id]** Parousia: 1 (Task: pg_010)
- **[lote_id]** Lote C: 19 (Task: pg_010)
- **[solved_sql]** task_sql::pg_010: question=Mostre o total de Marmitas do lote C da fazenda Parousia em janeiro e fevereiro de 2026. || sql=SELECT SUM(m.value) AS total_marmitas
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Marmitas'
  AND l.name = 'Lote C'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_010)
- **[stage_metrics]** task_metrics::pg_010: {"planner_ms": 4313.77, "sql_generator_ms": 5199.06, "executor_repair_llm_ms": 2879.43, "executor_repair_attempts": 2.0, "executor_repair_ms": 175.2} (Task: pg_010)
- **[kpi_id]** preco_leite: 106 (Task: pg_011)
- **[farm_id]** Parousia: 1 (Task: pg_011)
- **[solved_sql]** task_sql::pg_011: question=Mostre o preco_leite mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS preco_leite_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'preco_leite'
ORDER BY l.id, m.date_record DESC; (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_011: {"planner_ms": 3622.88, "sql_generator_ms": 5740.83, "executor_repair_ms": 110.51} (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_012: {"planner_ms": 3626.11, "sql_generator_ms": 5081.67, "executor_repair_llm_ms": 2833.5, "executor_repair_attempts": 2.0, "executor_repair_ms": 5702.06} (Task: pg_012)
- **[kpi_id]** fat: 104 (Task: pg_013)
- **[kpi_id]** pro: 105 (Task: pg_013)
- **[farm_id]** Parousia: 1 (Task: pg_013)
- **[solved_sql]** task_sql::pg_013: question=Mostre as medias de gordura (fat) e proteina (pro) por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT m.value, k.name_kpi, l.name AS lote, m.date_record
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi IN ('fat', 'pro')
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
LIMIT 5; (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_013: {"planner_ms": 4337.18, "sql_generator_ms": 5430.99, "executor_repair_ms": 118.33} (Task: pg_013)
- **[KPI]** Total Feed Cost: 12345.67 (Task: pg_014)
- **[farm_id]** Parousia: 1 (Task: pg_014)
- **[solved_sql]** task_sql::pg_014: question=Liste os 3 maiores valores de Total Feed Cost da fazenda Parousia em fevereiro de 2026. || sql=SELECT m.value, f.name AS farm_name, k.name_kpi, l.name AS lote_name, m.date_record
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Total Feed Cost'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
LIMIT 5; (Task: pg_014)
- **[stage_metrics]** task_metrics::pg_014: {"planner_ms": 4660.64, "sql_generator_ms": 5091.55, "executor_repair_ms": 109.96} (Task: pg_014)
- **[lote_id]** Lote A: 17 (Task: pg_015)
- **[lote_id]** Lote B: 18 (Task: pg_015)
- **[solved_sql]** task_sql::pg_015: question=Qual a diferenca da producao total entre Lote A e Lote B na fazenda Parousia em fevereiro de 2026 (A menos B)? || sql=WITH prod AS (
  SELECT l.name AS lote,
         SUM(m.value) AS soma_producao
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  JOIN public.lote l ON l.id = m.lote_id
  WHERE f.name = 'Parousia'
    AND k.name_kpi = 'Producao'
    AND m.date_record >= DATE '2026-02-01'
    AND m.date_record < DATE '2026-03-01'
    AND l.name IN ('Lote A', 'Lote B')
  GROUP BY l.name
)
SELECT MAX(CASE WHEN lote = 'Lote A' THEN soma_producao END)
       - MAX(CASE WHEN lote = 'Lote B' THEN soma_producao END) AS diferenca_a_menos_b
FROM prod; (Task: pg_015)
- **[stage_metrics]** task_metrics::pg_015: {"planner_ms": 4785.44, "sql_generator_ms": 5942.64, "executor_repair_ms": 174.61} (Task: pg_015)
- **[kpi_id]** Producao: 104 (Task: pg_016)
- **[farm_id]** Parousia: 1 (Task: pg_016)
- **[solved_sql]** task_sql::pg_016: question=Quantas medicoes de Producao existem por lote na fazenda Parousia? || sql=SELECT l.name AS lote, COUNT(*) AS quantidade_medicoes
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia' AND k.name_kpi = 'Producao'
GROUP BY l.name
ORDER BY l.name; (Task: pg_016)
- **[stage_metrics]** task_metrics::pg_016: {"planner_ms": 3726.17, "sql_generator_ms": 4272.43, "executor_repair_ms": 113.98} (Task: pg_016)
- **[kpi_mapping]** gordura: fat (Task: pg_017)
- **[kpi_mapping]** proteina: pro (Task: pg_017)
- **[kpi_mapping]** preco: preco_leite (Task: pg_017)
- **[solved_sql]** task_sql::pg_017: question=Mostre o valor mais recente dos atributos gordura, proteina e preco da tabela dado_complementar. || sql=SELECT DISTINCT ON (dc.atributo)
  dc.atributo,
  dc.value AS valor_mais_recente,
  dc.data_ref AS data_ref
FROM public.dado_complementar dc
WHERE dc.atributo IN ('gordura', 'proteina', 'preco')
ORDER BY dc.atributo, dc.data_ref DESC; (Task: pg_017)
- **[stage_metrics]** task_metrics::pg_017: {"planner_ms": 3217.07, "sql_generator_ms": 2550.41, "executor_repair_ms": 100.99} (Task: pg_017)
- **[farm_id]** Parousia: 1 (Task: pg_018)
- **[kpi_id]** Producao: 104 (Task: pg_018)
- **[solved_sql]** task_sql::pg_018: question=Mostre a soma mensal de Producao da fazenda Parousia. || sql=SELECT DATE_TRUNC('month', measure.date_record)::date AS mes, SUM(measure.value) AS soma_producao
FROM public.measure
JOIN public.kpi ON kpi.id = measure.id_kpi_mea
JOIN public.farm ON farm.id = measure.farm_id
WHERE kpi.name_kpi = 'Producao'
  AND farm.name = 'Parousia'
GROUP BY mes
ORDER BY mes; (Task: pg_018)
- **[stage_metrics]** task_metrics::pg_018: {"planner_ms": 3746.95, "sql_generator_ms": 3024.62, "executor_repair_ms": 118.18} (Task: pg_018)
- **[kpi_id]** Producao: 104 (Task: pg_019)
- **[solved_sql]** task_sql::pg_019: question=Pela view mensal, mostre a soma de Producao por lote em fevereiro de 2026. || sql=SELECT 
    l.name AS lote,
    DATE_TRUNC('month', m.date_record)::date AS mes,
    SUM(m.value) AS soma_producao
FROM 
    public.measure m
JOIN 
    public.lote l ON l.id = m.lote_id
JOIN 
    public.kpi k ON k.id = m.id_kpi_mea
WHERE 
    k.name_kpi = 'Producao'
    AND m.date_record >= DATE '2026-02-01'
    AND m.date_record < DATE '2026-03-01'
GROUP BY 
    l.name, mes
ORDER BY 
    mes, lote; (Task: pg_019)
- **[stage_metrics]** task_metrics::pg_019: {"planner_ms": 4149.2, "sql_generator_ms": 5520.82, "executor_repair_llm_ms": 3419.65, "executor_repair_attempts": 2.0, "executor_repair_ms": 120.32} (Task: pg_019)
- **[kpi_id]** Producao: 104 (Task: pg_020)
- **[farm_id]** Parousia: 1 (Task: pg_020)
- **[solved_sql]** task_sql::pg_020: question=Pela view enriquecida, mostre a media de quality_score de Producao por lote na fazenda Parousia entre janeiro e fevereiro de 2026. || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_quality_score
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_020)
- **[stage_metrics]** task_metrics::pg_020: {"planner_ms": 4199.74, "sql_generator_ms": 5830.28, "executor_repair_ms": 121.85} (Task: pg_020)
- **[farm_id]** Parousia: 1 (Task: pg_001)
- **[kpi_id]** Producao: 104 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Mostre a produção total da fazenda Parousia em 2026. || sql=SELECT SUM(m.value) AS producao_total_2026
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 3999.11, "sql_generator_ms": 4554.14, "executor_repair_ms": 111.75} (Task: pg_001)
- **[kpi_id]** Producao: 104 (Task: pg_002)
- **[farm_id]** Parousia: 1 (Task: pg_002)
- **[solved_sql]** task_sql::pg_002: question=Mostre a produção total da fazenda Parousia em janeiro de 2026. || sql=SELECT SUM(m.value) AS total_producao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'; (Task: pg_002)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 3812.33, "sql_generator_ms": 2807.01, "executor_repair_ms": 102.96} (Task: pg_002)
- **[farm_id]** Parousia: 1 (Task: pg_003)
- **[kpi_id]** Producao: 104 (Task: pg_003)
- **[solved_sql]** task_sql::pg_003: question=Mostre a media de producao por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote, AVG(m.value) AS media_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_003)
- **[stage_metrics]** task_metrics::pg_003: {"planner_ms": 4518.62, "sql_generator_ms": 4998.9, "executor_repair_ms": 116.79} (Task: pg_003)
- **[kpi_id]** Producao: 104 (Task: pg_004)
- **[farm_id]** Parousia: 1 (Task: pg_004)
- **[solved_sql]** task_sql::pg_004: question=Mostre a producao mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS producao_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
ORDER BY l.id, m.date_record DESC; (Task: pg_004)
- **[stage_metrics]** task_metrics::pg_004: {"planner_ms": 3486.73, "sql_generator_ms": 5620.36, "executor_repair_ms": 109.93} (Task: pg_004)
- **[farm_id]** Parousia: 1 (Task: pg_005)
- **[kpi_id]** Producao: 104 (Task: pg_005)
- **[solved_sql]** task_sql::pg_005: question=Mostre a produção total da fazenda Parousia em fevereiro de 2026. || sql=SELECT SUM(m.value) AS producao_total
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_005)
- **[stage_metrics]** task_metrics::pg_005: {"planner_ms": 3722.15, "sql_generator_ms": 2768.82, "executor_repair_ms": 122.65} (Task: pg_005)
- **[farm_id]** Parousia: 1 (Task: pg_006)
- **[kpi_id]** consumo_medio: 107 (Task: pg_006)
- **[solved_sql]** task_sql::pg_006: question=Qual lote teve a maior media de consumo_medio na fazenda Parousia em fevereiro de 2026? || sql=SELECT m.farm_id, f.name AS farm_name, k.name_kpi, m.date_record, m.value
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'consumo_medio'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
LIMIT 5; (Task: pg_006)
- **[stage_metrics]** task_metrics::pg_006: {"planner_ms": 4451.04, "sql_generator_ms": 5533.49, "executor_repair_ms": 121.25} (Task: pg_006)
- **[id_kpi_mea]** Feed Cost: 118 (Task: pg_007)
- **[farm_id]** Parousia: 1 (Task: pg_007)
- **[solved_sql]** task_sql::pg_007: question=Mostre a media de Feed Cost por lote na fazenda Parousia em janeiro de 2026. || sql=SELECT l.name AS lote, AVG(m.value) AS media_feed_cost
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Cost'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_007)
- **[stage_metrics]** task_metrics::pg_007: {"planner_ms": 4402.32, "sql_generator_ms": 4985.48, "executor_repair_ms": 113.71} (Task: pg_007)
- **[farm_id]** Parousia: 1 (Task: pg_008)
- **[lote_id]** Lote D: 20 (Task: pg_008)
- **[solved_sql]** task_sql::pg_008: question=Mostre o DEL mais recente do lote D da fazenda Parousia. || sql=SELECT m.value AS del_mais_recente,
       m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote D'
  AND k.name_kpi = 'DEL'
ORDER BY m.date_record DESC
LIMIT 1; (Task: pg_008)
- **[stage_metrics]** task_metrics::pg_008: {"planner_ms": 3702.08, "sql_generator_ms": 2797.53, "executor_repair_ms": 101.98} (Task: pg_008)
- **[id_kpi_mea]** Feed Efficiency: 118 (Task: pg_009)
- **[solved_sql]** task_sql::pg_009: question=Mostre a media de Feed Efficiency por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT 
  l.name AS lote,
  AVG(m.value) AS media_feed_efficiency
FROM 
  public.measure m
JOIN 
  public.farm f ON f.id = m.farm_id
JOIN 
  public.kpi k ON k.id = m.id_kpi_mea
JOIN 
  public.lote l ON l.id = m.lote_id
WHERE 
  f.name = 'Parousia'
  AND k.name_kpi = 'Feed Efficiency'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY 
  l.name
ORDER BY 
  l.name; (Task: pg_009)
- **[stage_metrics]** task_metrics::pg_009: {"planner_ms": 4308.57, "sql_generator_ms": 3242.96, "executor_repair_ms": 114.66} (Task: pg_009)
- **[id_kpi_mea]** Marmitas: 117 (Task: pg_010)
- **[farm_id]** Parousia: 1 (Task: pg_010)
- **[lote_id]** Lote C: 19 (Task: pg_010)
- **[solved_sql]** task_sql::pg_010: question=Mostre o total de Marmitas do lote C da fazenda Parousia em janeiro e fevereiro de 2026. || sql=SELECT SUM(m.value) AS total_marmitas
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote C'
  AND k.name_kpi = 'Marmitas'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_010)
- **[stage_metrics]** task_metrics::pg_010: {"planner_ms": 4137.59, "sql_generator_ms": 4840.56, "executor_repair_ms": 158.83} (Task: pg_010)
- **[kpi_id]** preco_leite: 106 (Task: pg_011)
- **[farm_id]** Parousia: 1 (Task: pg_011)
- **[solved_sql]** task_sql::pg_011: question=Mostre o preco_leite mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS preco_leite_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'preco_leite'
ORDER BY l.id, m.date_record DESC; (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_011: {"planner_ms": 3501.16, "sql_generator_ms": 5874.85, "executor_repair_ms": 113.31} (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_012: {"planner_ms": 3629.78, "sql_generator_ms": 6225.41, "executor_repair_llm_ms": 2565.78, "executor_repair_attempts": 2.0, "executor_repair_ms": 5780.29} (Task: pg_012)
- **[kpi_id]** fat: 104 (Task: pg_013)
- **[kpi_id]** pro: 105 (Task: pg_013)
- **[farm_id]** Parousia: 1 (Task: pg_013)
- **[solved_sql]** task_sql::pg_013: question=Mostre as medias de gordura (fat) e proteina (pro) por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT m.value, k.name_kpi, l.name AS lote_name
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi IN ('fat', 'pro')
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
LIMIT 5; (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_013: {"planner_ms": 4376.85, "sql_generator_ms": 5045.58, "executor_repair_ms": 103.73} (Task: pg_013)
- **[id_kpi_mea]** Total Feed Cost: 118 (Task: pg_014)
- **[farm_id]** Parousia: 1 (Task: pg_014)
- **[solved_sql]** task_sql::pg_014: question=Liste os 3 maiores valores de Total Feed Cost da fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote,
       m.date_record AS data_registro,
       m.value AS total_feed_cost
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Total Feed Cost'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
ORDER BY m.value DESC
LIMIT 3; (Task: pg_014)
- **[stage_metrics]** task_metrics::pg_014: {"planner_ms": 4400.79, "sql_generator_ms": 3021.51, "executor_repair_ms": 109.17} (Task: pg_014)
- **[id_kpi_mea]** Producao: 104 (Task: pg_015)
- **[farm_id]** Parousia: 1 (Task: pg_015)
- **[lote_id]** Lote A: 17 (Task: pg_015)
- **[lote_id]** Lote B: 18 (Task: pg_015)
- **[solved_sql]** task_sql::pg_015: question=Qual a diferenca da producao total entre Lote A e Lote B na fazenda Parousia em fevereiro de 2026 (A menos B)? || sql=WITH prod AS (
  SELECT l.name AS lote,
         SUM(m.value) AS soma_producao
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  JOIN public.lote l ON l.id = m.lote_id
  WHERE f.name = 'Parousia'
    AND k.name_kpi = 'Producao'
    AND l.name IN ('Lote A', 'Lote B')
    AND m.date_record >= DATE '2026-02-01'
    AND m.date_record < DATE '2026-03-01'
  GROUP BY l.name
)
SELECT MAX(CASE WHEN lote = 'Lote A' THEN soma_producao END)
       - MAX(CASE WHEN lote = 'Lote B' THEN soma_producao END) AS diferenca_a_menos_b
FROM prod; (Task: pg_015)
- **[stage_metrics]** task_metrics::pg_015: {"planner_ms": 4481.4, "sql_generator_ms": 5933.6, "executor_repair_ms": 158.69} (Task: pg_015)
- **[id_kpi_mea]** Producao: 104 (Task: pg_016)
- **[farm_id]** Parousia: 1 (Task: pg_016)
- **[solved_sql]** task_sql::pg_016: question=Quantas medicoes de Producao existem por lote na fazenda Parousia? || sql=SELECT l.name AS lote, COUNT(*) AS quantidade_medicoes
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
GROUP BY l.name
ORDER BY l.name; (Task: pg_016)
- **[stage_metrics]** task_metrics::pg_016: {"planner_ms": 3748.02, "sql_generator_ms": 2632.24, "executor_repair_ms": 121.58} (Task: pg_016)
- **[kpi_mapping]** gordura: fat (Task: pg_017)
- **[kpi_mapping]** proteina: pro (Task: pg_017)
- **[kpi_mapping]** preco: preco_leite (Task: pg_017)
- **[solved_sql]** task_sql::pg_017: question=Mostre o valor mais recente dos atributos gordura, proteina e preco da tabela dado_complementar. || sql=SELECT DISTINCT ON (atributo) atributo, value, data_ref
FROM dado_complementar
WHERE atributo IN ('gordura', 'proteina', 'preco')
ORDER BY atributo, data_ref DESC; (Task: pg_017)
- **[stage_metrics]** task_metrics::pg_017: {"planner_ms": 3181.61, "sql_generator_ms": 4360.87, "executor_repair_ms": 109.37} (Task: pg_017)
- **[farm_id]** Parousia: 1 (Task: pg_018)
- **[id_kpi_mea]** Producao: 104 (Task: pg_018)
- **[solved_sql]** task_sql::pg_018: question=Mostre a soma mensal de Producao da fazenda Parousia. || sql=SELECT 
  DATE_TRUNC('month', m.date_record)::date AS data,
  SUM(m.value) AS soma_producao
FROM 
  public.measure m
JOIN 
  public.kpi k ON k.id = m.id_kpi_mea
JOIN 
  public.farm f ON f.id = m.farm_id
WHERE 
  k.name_kpi = 'Producao'
  AND f.name = 'Parousia'
GROUP BY 
  DATE_TRUNC('month', m.date_record)::date
ORDER BY 
  data; (Task: pg_018)
- **[stage_metrics]** task_metrics::pg_018: {"planner_ms": 3697.91, "sql_generator_ms": 2847.49, "executor_repair_ms": 116.8} (Task: pg_018)
- **[id_kpi_mea]** Producao: 104 (Task: pg_019)
- **[solved_sql]** task_sql::pg_019: question=Pela view mensal, mostre a soma de Producao por lote em fevereiro de 2026. || sql=SELECT l.name AS lote,
       DATE_TRUNC('month', m.date_record)::date AS mes,
       SUM(m.value) AS soma_producao
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name, mes
ORDER BY mes; (Task: pg_019)
- **[stage_metrics]** task_metrics::pg_019: {"planner_ms": 4200.81, "sql_generator_ms": 4867.11, "executor_repair_llm_ms": 3355.25, "executor_repair_attempts": 2.0, "executor_repair_ms": 118.7} (Task: pg_019)
- **[id_kpi_mea]** Producao: 104 (Task: pg_020)
- **[farm_id]** Parousia: 1 (Task: pg_020)
- **[solved_sql]** task_sql::pg_020: question=Pela view enriquecida, mostre a media de quality_score de Producao por lote na fazenda Parousia entre janeiro e fevereiro de 2026. || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_quality_score
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_020)
- **[stage_metrics]** task_metrics::pg_020: {"planner_ms": 4357.65, "sql_generator_ms": 3091.06, "executor_repair_ms": 102.37} (Task: pg_020)
- **[farm_id]** Parousia: 1 (Task: pg_001)
- **[id_kpi_mea]** Producao: 104 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Mostre a produção total da fazenda Parousia em 2026. || sql=SELECT SUM(m.value) AS producao_total_2026
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 4029.17, "sql_generator_ms": 2759.82, "executor_repair_ms": 112.5} (Task: pg_001)
- **[id_kpi_mea]** Producao: 104 (Task: pg_002)
- **[farm_id]** Parousia: 1 (Task: pg_002)
- **[solved_sql]** task_sql::pg_002: question=Mostre a produção total da fazenda Parousia em janeiro de 2026. || sql=SELECT SUM(measure.value) AS total_producao
FROM measure
JOIN farm ON measure.farm_id = farm.id
JOIN kpi ON measure.id_kpi_mea = kpi.id
WHERE farm.name = 'Parousia'
  AND kpi.name_kpi = 'Producao'
  AND measure.date_record >= DATE '2026-01-01'
  AND measure.date_record < DATE '2026-02-01'; (Task: pg_002)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 3775.04, "sql_generator_ms": 4817.32, "executor_repair_llm_ms": 2548.66, "executor_repair_attempts": 1.0, "executor_repair_ms": 2779.96} (Task: pg_002)
- **[farm_id]** Parousia: 1 (Task: pg_003)
- **[id_kpi_mea]** Producao: 104 (Task: pg_003)
- **[solved_sql]** task_sql::pg_003: question=Mostre a media de producao por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote, AVG(m.value) AS media_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'Producao'
  AND f.name = 'Parousia'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_003)
- **[stage_metrics]** task_metrics::pg_003: {"planner_ms": 4167.31, "sql_generator_ms": 5126.0, "executor_repair_ms": 112.99} (Task: pg_003)
- **[id_kpi_mea]** Producao: 104 (Task: pg_004)
- **[farm_id]** Parousia: 1 (Task: pg_004)
- **[solved_sql]** task_sql::pg_004: question=Mostre a producao mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS producao_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
ORDER BY l.id, m.date_record DESC; (Task: pg_004)
- **[stage_metrics]** task_metrics::pg_004: {"planner_ms": 3769.85, "sql_generator_ms": 5001.74, "executor_repair_ms": 113.66} (Task: pg_004)
- **[farm_id]** Parousia: 1 (Task: pg_005)
- **[id_kpi_mea]** Producao: 104 (Task: pg_005)
- **[solved_sql]** task_sql::pg_005: question=Mostre a produção total da fazenda Parousia em fevereiro de 2026. || sql=SELECT SUM(m.value) AS producao_total
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_005)
- **[stage_metrics]** task_metrics::pg_005: {"planner_ms": 3737.89, "sql_generator_ms": 2799.85, "executor_repair_ms": 123.69} (Task: pg_005)
- **[farm_id]** Parousia: 1 (Task: pg_006)
- **[kpi_id]** consumo_medio: 107 (Task: pg_006)
- **[solved_sql]** task_sql::pg_006: question=Qual lote teve a maior media de consumo_medio na fazenda Parousia em fevereiro de 2026? || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_consumo_medio_fev
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'consumo_medio'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY media_consumo_medio_fev DESC
LIMIT 1; (Task: pg_006)
- **[stage_metrics]** task_metrics::pg_006: {"planner_ms": 3996.2, "sql_generator_ms": 5919.67, "executor_repair_ms": 103.55} (Task: pg_006)
- **[id_kpi_mea]** Feed Cost: 118 (Task: pg_007)
- **[farm_id]** Parousia: 1 (Task: pg_007)
- **[solved_sql]** task_sql::pg_007: question=Mostre a media de Feed Cost por lote na fazenda Parousia em janeiro de 2026. || sql=SELECT * FROM kpi LIMIT 5; (Task: pg_007)
- **[stage_metrics]** task_metrics::pg_007: {"planner_ms": 4144.82, "sql_generator_ms": 4279.73, "executor_repair_ms": 126.4} (Task: pg_007)
- **[farm_id]** Parousia: 1 (Task: pg_008)
- **[lote_id]** Lote D: 20 (Task: pg_008)
- **[solved_sql]** task_sql::pg_008: question=Mostre o DEL mais recente do lote D da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  m.value AS metric,
  m.date_record AS data
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'DEL'
  AND l.name = 'Lote D'
ORDER BY l.id, m.date_record DESC; (Task: pg_008)
- **[stage_metrics]** task_metrics::pg_008: {"planner_ms": 3605.97, "sql_generator_ms": 2833.36, "executor_repair_ms": 128.25} (Task: pg_008)
- **[id_kpi_mea]** Feed Efficiency: 118 (Task: pg_009)
- **[solved_sql]** task_sql::pg_009: question=Mostre a media de Feed Efficiency por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_feed_efficiency
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Efficiency'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_009)
- **[stage_metrics]** task_metrics::pg_009: {"planner_ms": 4270.27, "sql_generator_ms": 5031.35, "executor_repair_ms": 114.84} (Task: pg_009)
- **[id_kpi_mea]** Marmitas: 117 (Task: pg_010)
- **[farm_id]** Parousia: 1 (Task: pg_010)
- **[lote_id]** Lote C: 19 (Task: pg_010)
- **[solved_sql]** task_sql::pg_010: question=Mostre o total de Marmitas do lote C da fazenda Parousia em janeiro e fevereiro de 2026. || sql=SELECT SUM(m.value) AS total_marmitas
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote C'
  AND k.name_kpi = 'Marmitas'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_010)
- **[stage_metrics]** task_metrics::pg_010: {"planner_ms": 4538.53, "sql_generator_ms": 3178.69, "executor_repair_llm_ms": 3281.4, "executor_repair_attempts": 2.0, "executor_repair_ms": 108.68} (Task: pg_010)
- **[kpi_id]** preco_leite: 106 (Task: pg_011)
- **[farm_id]** Parousia: 1 (Task: pg_011)
- **[solved_sql]** task_sql::pg_011: question=Mostre o preco_leite mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS preco_leite_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'preco_leite'
ORDER BY l.id, m.date_record DESC; (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_011: {"planner_ms": 3929.36, "sql_generator_ms": 5152.32, "executor_repair_ms": 128.05} (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_012: {"planner_ms": 3908.19, "sql_generator_ms": 5281.42, "executor_repair_llm_ms": 2867.27, "executor_repair_attempts": 2.0, "executor_repair_ms": 5807.15} (Task: pg_012)
- **[kpi_id]** fat: 104 (Task: pg_013)
- **[kpi_id]** pro: 105 (Task: pg_013)
- **[farm_id]** Parousia: 1 (Task: pg_013)
- **[solved_sql]** task_sql::pg_013: question=Mostre as medias de gordura (fat) e proteina (pro) por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote,
       AVG(CASE WHEN k.name_kpi = 'fat' THEN m.value END) AS media_gordura_fev,
       AVG(CASE WHEN k.name_kpi = 'pro' THEN m.value END) AS media_proteina_fev
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi IN ('fat', 'pro')
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_013: {"planner_ms": 4689.25, "sql_generator_ms": 5177.44, "executor_repair_ms": 112.86} (Task: pg_013)
- **[kpi_id]** Total Feed Cost: 106 (Task: pg_014)
- **[farm_id]** Parousia: 1 (Task: pg_014)
- **[solved_sql]** task_sql::pg_014: question=Liste os 3 maiores valores de Total Feed Cost da fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote,
       m.date_record AS data_registro,
       m.value AS total_feed_cost
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Total Feed Cost'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
ORDER BY m.value DESC
LIMIT 3; (Task: pg_014)
- **[stage_metrics]** task_metrics::pg_014: {"planner_ms": 4465.26, "sql_generator_ms": 3181.79, "executor_repair_ms": 110.8} (Task: pg_014)
- **[kpi_id]** Producao: 104 (Task: pg_015)
- **[solved_sql]** task_sql::pg_015: question=Qual a diferenca da producao total entre Lote A e Lote B na fazenda Parousia em fevereiro de 2026 (A menos B)? || sql=WITH prod AS (
  SELECT l.name AS lote,
         SUM(m.value) AS soma_producao
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  JOIN public.lote l ON l.id = m.lote_id
  WHERE f.name = 'Parousia'
    AND k.name_kpi = 'Producao'
    AND l.name IN ('Lote A', 'Lote B')
    AND m.date_record >= DATE '2026-02-01'
    AND m.date_record < DATE '2026-03-01'
  GROUP BY l.name
)
SELECT MAX(CASE WHEN lote = 'Lote A' THEN soma_producao END)
       - MAX(CASE WHEN lote = 'Lote B' THEN soma_producao END) AS diferenca_a_menos_b
FROM prod; (Task: pg_015)
- **[stage_metrics]** task_metrics::pg_015: {"planner_ms": 4691.78, "sql_generator_ms": 3736.79, "executor_repair_ms": 117.69} (Task: pg_015)
- **[kpi_id]** Producao: 104 (Task: pg_016)
- **[solved_sql]** task_sql::pg_016: question=Quantas medicoes de Producao existem por lote na fazenda Parousia? || sql=SELECT l.name AS lote,
       COUNT(m.id) AS quantidade_medicoes_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
GROUP BY l.name
ORDER BY l.name; (Task: pg_016)
- **[stage_metrics]** task_metrics::pg_016: {"planner_ms": 3402.5, "sql_generator_ms": 2709.81, "executor_repair_ms": 116.71} (Task: pg_016)
- **[kpi_id]** gordura: 104 (Task: pg_017)
- **[kpi_id]** proteina: 105 (Task: pg_017)
- **[kpi_id]** preco_leite: 106 (Task: pg_017)
- **[solved_sql]** task_sql::pg_017: question=Mostre o valor mais recente dos atributos gordura, proteina e preco da tabela dado_complementar. || sql=SELECT DISTINCT ON (dc.atributo)
  dc.atributo,
  dc.value AS valor_mais_recente,
  dc.data_ref AS data_ref
FROM public.dado_complementar dc
WHERE dc.atributo IN ('gordura', 'proteina', 'preco')
ORDER BY dc.atributo, dc.data_ref DESC; (Task: pg_017)
- **[stage_metrics]** task_metrics::pg_017: {"planner_ms": 3211.06, "sql_generator_ms": 2576.12, "executor_repair_ms": 122.87} (Task: pg_017)
- **[kpi_id]** Producao: 104 (Task: pg_018)
- **[solved_sql]** task_sql::pg_018: question=Mostre a soma mensal de Producao da fazenda Parousia. || sql=SELECT DATE_TRUNC('month', measure.date_record)::date AS mes, SUM(measure.value) AS soma_producao
FROM measure
JOIN kpi ON measure.id_kpi_mea = kpi.id
JOIN farm ON measure.farm_id = farm.id
WHERE kpi.name_kpi = 'Producao'
  AND farm.name = 'Parousia'
GROUP BY mes
ORDER BY mes; (Task: pg_018)
- **[stage_metrics]** task_metrics::pg_018: {"planner_ms": 3693.66, "sql_generator_ms": 3069.11, "executor_repair_ms": 115.17} (Task: pg_018)
- **[kpi_id]** Producao: 104 (Task: pg_019)
- **[solved_sql]** task_sql::pg_019: question=Pela view mensal, mostre a soma de Producao por lote em fevereiro de 2026. || sql=SELECT measure.value, measure.date_record, lote.name AS lote_name
FROM measure
JOIN lote ON measure.lote_id = lote.id
JOIN kpi ON measure.id_kpi_mea = kpi.id
WHERE kpi.name_kpi = 'Producao'
  AND DATE_TRUNC('month', measure.date_record)::date = '2026-02-01'
LIMIT 5; (Task: pg_019)
- **[stage_metrics]** task_metrics::pg_019: {"planner_ms": 3783.51, "sql_generator_ms": 4397.48, "executor_repair_ms": 107.1} (Task: pg_019)
- **[kpi_id]** Producao: 104 (Task: pg_020)
- **[solved_sql]** task_sql::pg_020: question=Pela view enriquecida, mostre a media de quality_score de Producao por lote na fazenda Parousia entre janeiro e fevereiro de 2026. || sql=SELECT l.name AS lote,
       AVG(v.quality_score) AS media_quality_score_producao
FROM v_measure_enriched v
JOIN public.farm f ON f.id = v.farm_id
JOIN public.lote l ON l.id = v.lote_id
JOIN public.kpi k ON k.id = v.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND v.date_record >= DATE '2026-01-01'
  AND v.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_020)
- **[stage_metrics]** task_metrics::pg_020: {"planner_ms": 4471.54, "sql_generator_ms": 5691.26, "executor_repair_ms": 111.31} (Task: pg_020)
- **[kpi_id]** Producao: 104 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Mostre a produção total da fazenda Parousia em 2026. || sql=SELECT SUM(m.value)::numeric AS producao_total_2026
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 3923.71, "sql_generator_ms": 5737.36, "executor_repair_ms": 105.47} (Task: pg_001)
- **[kpi_id]** Producao: 104 (Task: pg_002)
- **[solved_sql]** task_sql::pg_002: question=Mostre a produção total da fazenda Parousia em janeiro de 2026. || sql=SELECT SUM(m.value) AS producao_total
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN farm f ON f.id = m.farm_id
WHERE k.name_kpi = 'Producao'
  AND f.name = 'Parousia'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'; (Task: pg_002)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 4014.9, "sql_generator_ms": 4775.33, "executor_repair_llm_ms": 2696.63, "executor_repair_attempts": 2.0, "executor_repair_ms": 167.14} (Task: pg_002)
- **[kpi_id]** Producao: 104 (Task: pg_003)
- **[solved_sql]** task_sql::pg_003: question=Mostre a media de producao por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_003)
- **[stage_metrics]** task_metrics::pg_003: {"planner_ms": 4519.12, "sql_generator_ms": 3114.26, "executor_repair_ms": 111.81} (Task: pg_003)
- **[kpi_id]** Producao: 104 (Task: pg_004)
- **[solved_sql]** task_sql::pg_004: question=Mostre a producao mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS producao_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
ORDER BY l.id, m.date_record DESC; (Task: pg_004)
- **[stage_metrics]** task_metrics::pg_004: {"planner_ms": 3801.24, "sql_generator_ms": 4718.44, "executor_repair_ms": 105.21} (Task: pg_004)
- **[kpi_id]** Producao: 104 (Task: pg_005)
- **[solved_sql]** task_sql::pg_005: question=Mostre a produção total da fazenda Parousia em fevereiro de 2026. || sql=SELECT SUM(m.value) AS producao_total
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_005)
- **[stage_metrics]** task_metrics::pg_005: {"planner_ms": 3745.39, "sql_generator_ms": 2777.87, "executor_repair_ms": 114.35} (Task: pg_005)
- **[lote_id]** Lote A: 17 (Task: pg_006)
- **[farm_id]** Parousia: 1 (Task: pg_006)
- **[solved_sql]** task_sql::pg_006: question=Qual lote teve a maior media de consumo_medio na fazenda Parousia em fevereiro de 2026? || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_consumo_medio_fev
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'consumo_medio'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY media_consumo_medio_fev DESC
LIMIT 1; (Task: pg_006)
- **[stage_metrics]** task_metrics::pg_006: {"planner_ms": 4211.59, "sql_generator_ms": 3244.37, "executor_repair_ms": 119.94} (Task: pg_006)
- **[KPI]** Feed Cost: custo médio diário em R$ com alimentação para cada animal (Task: pg_007)
- **[farm_id]** Parousia: 1 (Task: pg_007)
- **[solved_sql]** task_sql::pg_007: question=Mostre a media de Feed Cost por lote na fazenda Parousia em janeiro de 2026. || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_feed_cost
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Cost'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_007)
- **[stage_metrics]** task_metrics::pg_007: {"planner_ms": 4244.77, "sql_generator_ms": 3149.33, "executor_repair_ms": 101.42} (Task: pg_007)
- **[farm_id]** Parousia: 1 (Task: pg_008)
- **[lote_id]** Lote D: 4 (Task: pg_008)
- **[solved_sql]** task_sql::pg_008: question=Mostre o DEL mais recente do lote D da fazenda Parousia. || sql=SELECT m.value, m.date_record
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote D'
  AND k.name_kpi = 'DEL'
ORDER BY m.date_record DESC
LIMIT 1; (Task: pg_008)
- **[stage_metrics]** task_metrics::pg_008: {"planner_ms": 3626.67, "sql_generator_ms": 4484.81, "executor_repair_ms": 122.6} (Task: pg_008)
- **[KPI]** Feed Efficiency: Eficiência alimentar. Relação entre a energia corrigida presente no leite e consumo de alimento (kg energia corrigida no leite / kg matéria seca) (Task: pg_009)
- **[farm_id]** Parousia: 1 (Task: pg_009)
- **[lote_id]** Lote A: 17 (Task: pg_009)
- **[solved_sql]** task_sql::pg_009: question=Mostre a media de Feed Efficiency por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_feed_efficiency
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Efficiency'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_009)
- **[stage_metrics]** task_metrics::pg_009: {"planner_ms": 4404.59, "sql_generator_ms": 3135.9, "executor_repair_ms": 112.34} (Task: pg_009)
- **[kpi_id]** Marmitas: 117 (Task: pg_010)
- **[farm_id]** Parousia: 1 (Task: pg_010)
- **[lote_id]** Lote C: 19 (Task: pg_010)
- **[solved_sql]** task_sql::pg_010: question=Mostre o total de Marmitas do lote C da fazenda Parousia em janeiro e fevereiro de 2026. || sql=SELECT SUM(m.value) AS total_marmitas
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote C'
  AND k.name_kpi = 'Marmitas'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'; (Task: pg_010)
- **[stage_metrics]** task_metrics::pg_010: {"planner_ms": 4210.72, "sql_generator_ms": 3070.39, "executor_repair_ms": 110.79} (Task: pg_010)
- **[KPI]** preco_leite: 106 (Task: pg_011)
- **[farm_id]** Parousia: 1 (Task: pg_011)
- **[solved_sql]** task_sql::pg_011: question=Mostre o preco_leite mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS preco_leite_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'preco_leite'
ORDER BY l.id, m.date_record DESC; (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_011: {"planner_ms": 3734.33, "sql_generator_ms": 5019.81, "executor_repair_ms": 117.15} (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_012: {"planner_ms": 3533.26, "sql_generator_ms": 5053.92, "executor_repair_llm_ms": 2916.24, "executor_repair_attempts": 2.0, "executor_repair_ms": 5846.53} (Task: pg_012)
- **[kpi_id]** fat: 104 (Task: pg_013)
- **[kpi_id]** pro: 105 (Task: pg_013)
- **[farm_id]** Parousia: 1 (Task: pg_013)
- **[solved_sql]** task_sql::pg_013: question=Mostre as medias de gordura (fat) e proteina (pro) por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote,
       AVG(CASE WHEN k.name_kpi = 'fat' THEN m.value END) AS media_gordura_fev,
       AVG(CASE WHEN k.name_kpi = 'pro' THEN m.value END) AS media_proteina_fev
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi IN ('fat', 'pro')
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_013: {"planner_ms": 5055.08, "sql_generator_ms": 3702.1, "executor_repair_ms": 105.97} (Task: pg_013)
- **[kpi_id]** Total Feed Cost: 104 (Task: pg_014)
- **[farm_id]** Parousia: 1 (Task: pg_014)
- **[solved_sql]** task_sql::pg_014: question=Liste os 3 maiores valores de Total Feed Cost da fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote,
       m.date_record AS data_registro,
       m.value AS total_feed_cost
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Total Feed Cost'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
ORDER BY m.value DESC
LIMIT 3; (Task: pg_014)
- **[stage_metrics]** task_metrics::pg_014: {"planner_ms": 4204.98, "sql_generator_ms": 3263.4, "executor_repair_ms": 102.64} (Task: pg_014)
- **[kpi_id]** Producao: 104 (Task: pg_015)
- **[farm_id]** Parousia: 1 (Task: pg_015)
- **[lote_id]** Lote A: 17 (Task: pg_015)
- **[lote_id]** Lote B: 18 (Task: pg_015)
- **[solved_sql]** task_sql::pg_015: question=Qual a diferenca da producao total entre Lote A e Lote B na fazenda Parousia em fevereiro de 2026 (A menos B)? || sql=WITH prod AS (
  SELECT l.name AS lote,
         SUM(m.value) AS soma_producao
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  JOIN public.lote l ON l.id = m.lote_id
  WHERE f.name = 'Parousia'
    AND k.name_kpi = 'Producao'
    AND l.name IN ('Lote A', 'Lote B')
    AND m.date_record >= DATE '2026-02-01'
    AND m.date_record < DATE '2026-03-01'
  GROUP BY l.name
)
SELECT MAX(CASE WHEN lote = 'Lote A' THEN soma_producao END)
       - MAX(CASE WHEN lote = 'Lote B' THEN soma_producao END) AS diferenca_a_menos_b
FROM prod; (Task: pg_015)
- **[stage_metrics]** task_metrics::pg_015: {"planner_ms": 4733.16, "sql_generator_ms": 3850.83, "executor_repair_ms": 120.73} (Task: pg_015)
- **[kpi_id]** Producao: 104 (Task: pg_016)
- **[farm_id]** Parousia: 1 (Task: pg_016)
- **[solved_sql]** task_sql::pg_016: question=Quantas medicoes de Producao existem por lote na fazenda Parousia? || sql=SELECT l.name AS lote, COUNT(m.id) AS quantidade_medicoes
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia' AND k.name_kpi = 'Producao'
GROUP BY l.name
ORDER BY l.name; (Task: pg_016)
- **[stage_metrics]** task_metrics::pg_016: {"planner_ms": 3856.62, "sql_generator_ms": 4198.09, "executor_repair_ms": 104.42} (Task: pg_016)
- **[KPI]** gordura: 104 (Task: pg_017)
- **[KPI]** proteina: 105 (Task: pg_017)
- **[KPI]** preco_leite: 106 (Task: pg_017)
- **[solved_sql]** task_sql::pg_017: question=Mostre o valor mais recente dos atributos gordura, proteina e preco da tabela dado_complementar. || sql=SELECT DISTINCT ON (dc.atributo)
  dc.atributo,
  dc.value AS valor_mais_recente,
  dc.data_ref AS data_ref
FROM public.dado_complementar dc
WHERE dc.atributo IN ('gordura', 'proteina', 'preco')
ORDER BY dc.atributo, dc.data_ref DESC; (Task: pg_017)
- **[stage_metrics]** task_metrics::pg_017: {"planner_ms": 3259.85, "sql_generator_ms": 2610.96, "executor_repair_ms": 111.01} (Task: pg_017)
- **[farm_id]** Parousia: 1 (Task: pg_018)
- **[kpi_id]** Producao: 104 (Task: pg_018)
- **[solved_sql]** task_sql::pg_018: question=Mostre a soma mensal de Producao da fazenda Parousia. || sql=SELECT DATE_TRUNC('month', measure.date_record)::date AS mes,
       SUM(measure.value) AS soma_producao
FROM measure
JOIN farm ON measure.farm_id = farm.id
JOIN kpi ON measure.id_kpi_mea = kpi.id
WHERE farm.name = 'Parousia'
  AND kpi.name_kpi = 'Producao'
GROUP BY DATE_TRUNC('month', measure.date_record)::date
ORDER BY mes; (Task: pg_018)
- **[stage_metrics]** task_metrics::pg_018: {"planner_ms": 4136.63, "sql_generator_ms": 2762.59, "executor_repair_ms": 119.49} (Task: pg_018)
- **[kpi_id]** Producao: 104 (Task: pg_019)
- **[solved_sql]** task_sql::pg_019: question=Pela view mensal, mostre a soma de Producao por lote em fevereiro de 2026. || sql=SELECT l.name AS lote,
       DATE_TRUNC('month', m.date_record)::date AS mes,
       SUM(m.value) AS soma_producao_mes
FROM measure m
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'Producao'
  AND DATE_TRUNC('month', m.date_record)::date = '2026-02-01'
GROUP BY l.name, mes
ORDER BY l.name, mes; (Task: pg_019)
- **[stage_metrics]** task_metrics::pg_019: {"planner_ms": 3997.01, "sql_generator_ms": 4839.15, "executor_repair_ms": 110.4} (Task: pg_019)
- **[kpi_id]** Producao: 104 (Task: pg_020)
- **[farm_id]** Parousia: 1 (Task: pg_020)
- **[solved_sql]** task_sql::pg_020: question=Pela view enriquecida, mostre a media de quality_score de Producao por lote na fazenda Parousia entre janeiro e fevereiro de 2026. || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_quality_score_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_020)
- **[stage_metrics]** task_metrics::pg_020: {"planner_ms": 4454.42, "sql_generator_ms": 3128.26, "executor_repair_ms": 117.69} (Task: pg_020)
- **[farm_id]** Parousia: 1 (Task: pg_001)
- **[kpi_id]** Producao: 104 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Mostre a produção total da fazenda Parousia em 2026. || sql=SELECT SUM(m.value) AS producao_total_2026
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 3854.93, "sql_generator_ms": 2817.11, "executor_repair_ms": 111.23} (Task: pg_001)
- **[kpi_id]** Producao: 104 (Task: pg_002)
- **[farm_id]** Parousia: 1 (Task: pg_002)
- **[solved_sql]** task_sql::pg_002: question=Mostre a produção total da fazenda Parousia em janeiro de 2026. || sql=SELECT SUM(m.value) AS total_producao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'; (Task: pg_002)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 3746.18, "sql_generator_ms": 3350.58, "executor_repair_llm_ms": 2666.23, "executor_repair_attempts": 2.0, "executor_repair_ms": 118.54} (Task: pg_002)
- **[farm_id]** Parousia: 1 (Task: pg_003)
- **[kpi_id]** Producao: 104 (Task: pg_003)
- **[solved_sql]** task_sql::pg_003: question=Mostre a media de producao por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote, AVG(m.value) AS media_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'Producao'
  AND f.name = 'Parousia'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_003)
- **[stage_metrics]** task_metrics::pg_003: {"planner_ms": 4134.22, "sql_generator_ms": 5093.47, "executor_repair_ms": 109.97} (Task: pg_003)
- **[kpi_id]** Producao: 104 (Task: pg_004)
- **[farm_id]** Parousia: 1 (Task: pg_004)
- **[solved_sql]** task_sql::pg_004: question=Mostre a producao mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS producao_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
ORDER BY l.id, m.date_record DESC; (Task: pg_004)
- **[stage_metrics]** task_metrics::pg_004: {"planner_ms": 3666.17, "sql_generator_ms": 4834.7, "executor_repair_ms": 105.71} (Task: pg_004)
- **[farm_id]** Parousia: 1 (Task: pg_005)
- **[kpi_id]** Producao: 104 (Task: pg_005)
- **[solved_sql]** task_sql::pg_005: question=Mostre a produção total da fazenda Parousia em fevereiro de 2026. || sql=SELECT SUM(m.value) AS producao_total
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_005)
- **[stage_metrics]** task_metrics::pg_005: {"planner_ms": 3711.2, "sql_generator_ms": 2732.45, "executor_repair_llm_ms": 2694.27, "executor_repair_attempts": 2.0, "executor_repair_ms": 121.26} (Task: pg_005)
- **[farm_id]** Parousia: 1 (Task: pg_006)
- **[solved_sql]** task_sql::pg_006: question=Qual lote teve a maior media de consumo_medio na fazenda Parousia em fevereiro de 2026? || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_consumo_medio_fev
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'consumo_medio'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY media_consumo_medio_fev DESC
LIMIT 1; (Task: pg_006)
- **[stage_metrics]** task_metrics::pg_006: {"planner_ms": 4002.72, "sql_generator_ms": 5813.82, "executor_repair_ms": 117.95} (Task: pg_006)
- **[id_kpi_mea]** Feed Cost: 118 (Task: pg_007)
- **[farm_id]** Parousia: 1 (Task: pg_007)
- **[solved_sql]** task_sql::pg_007: question=Mostre a media de Feed Cost por lote na fazenda Parousia em janeiro de 2026. || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_feed_cost
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Cost'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_007)
- **[stage_metrics]** task_metrics::pg_007: {"planner_ms": 4086.83, "sql_generator_ms": 3100.65, "executor_repair_ms": 132.68} (Task: pg_007)
- **[farm_id]** Parousia: 1 (Task: pg_008)
- **[lote_id]** Lote D: 20 (Task: pg_008)
- **[solved_sql]** task_sql::pg_008: question=Mostre o DEL mais recente do lote D da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  m.value AS metric,
  m.date_record AS data
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'DEL'
  AND l.name = 'Lote D'
ORDER BY l.id, m.date_record DESC; (Task: pg_008)
- **[stage_metrics]** task_metrics::pg_008: {"planner_ms": 3559.35, "sql_generator_ms": 2837.75, "executor_repair_ms": 114.44} (Task: pg_008)
- **[id_kpi_mea]** Feed Efficiency: 118 (Task: pg_009)
- **[farm_id]** Parousia: 1 (Task: pg_009)
- **[solved_sql]** task_sql::pg_009: question=Mostre a media de Feed Efficiency por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_feed_efficiency
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Efficiency'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_009)
- **[stage_metrics]** task_metrics::pg_009: {"planner_ms": 4219.26, "sql_generator_ms": 4906.27, "executor_repair_ms": 110.41} (Task: pg_009)
- **[farm_id]** Parousia: 1 (Task: pg_010)
- **[lote_id]** Lote C: 19 (Task: pg_010)
- **[solved_sql]** task_sql::pg_010: question=Mostre o total de Marmitas do lote C da fazenda Parousia em janeiro e fevereiro de 2026. || sql=SELECT SUM(m.value) AS total_marmitas
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote C'
  AND k.name_kpi = 'Marmitas'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'; (Task: pg_010)
- **[stage_metrics]** task_metrics::pg_010: {"planner_ms": 4198.98, "sql_generator_ms": 2975.13, "executor_repair_llm_ms": 3110.56, "executor_repair_attempts": 2.0, "executor_repair_ms": 101.03} (Task: pg_010)
- **[kpi_id]** preco_leite: 106 (Task: pg_011)
- **[farm_id]** Parousia: 1 (Task: pg_011)
- **[solved_sql]** task_sql::pg_011: question=Mostre o preco_leite mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS preco_leite_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'preco_leite'
ORDER BY l.id, m.date_record DESC; (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_011: {"planner_ms": 3649.32, "sql_generator_ms": 4754.3, "executor_repair_ms": 124.89} (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_012: {"planner_ms": 3405.91, "sql_generator_ms": 5123.68, "executor_repair_llm_ms": 2826.51, "executor_repair_attempts": 2.0, "executor_repair_ms": 5715.49} (Task: pg_012)
- **[kpi_id]** fat: 104 (Task: pg_013)
- **[kpi_id]** pro: 105 (Task: pg_013)
- **[farm_id]** Parousia: 1 (Task: pg_013)
- **[solved_sql]** task_sql::pg_013: question=Mostre as medias de gordura (fat) e proteina (pro) por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote,
       AVG(CASE WHEN k.name_kpi = 'fat' THEN m.value END) AS media_gordura_fev,
       AVG(CASE WHEN k.name_kpi = 'pro' THEN m.value END) AS media_proteina_fev
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi IN ('fat', 'pro')
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_013: {"planner_ms": 4533.17, "sql_generator_ms": 5313.69, "executor_repair_ms": 115.62} (Task: pg_013)
- **[task_sql::pg_013]** Total Feed Cost: 12345.67 (Task: pg_014)
- **[farm_id]** Parousia: 1 (Task: pg_014)
- **[solved_sql]** task_sql::pg_014: question=Liste os 3 maiores valores de Total Feed Cost da fazenda Parousia em fevereiro de 2026. || sql=SELECT m.value, f.name AS farm_name, k.name_kpi, l.name AS lote_name, m.date_record
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Total Feed Cost'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
ORDER BY m.value DESC
LIMIT 5; (Task: pg_014)
- **[stage_metrics]** task_metrics::pg_014: {"planner_ms": 4494.07, "sql_generator_ms": 4998.37, "executor_repair_ms": 115.56} (Task: pg_014)
- **[stage_metrics]** task_metrics::pg_015: {"planner_ms": 4465.96, "sql_generator_ms": 7863.25, "executor_repair_llm_ms": 3718.57, "executor_repair_attempts": 2.0, "executor_repair_ms": 7498.19} (Task: pg_015)
- **[kpi_id]** Producao: 104 (Task: pg_016)
- **[farm_id]** Parousia: 1 (Task: pg_016)
- **[solved_sql]** task_sql::pg_016: question=Quantas medicoes de Producao existem por lote na fazenda Parousia? || sql=SELECT l.name AS lote,
       COUNT(m.id) AS quantidade_medicoes
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'Producao'
  AND f.name = 'Parousia'
GROUP BY l.name
ORDER BY l.name; (Task: pg_016)
- **[stage_metrics]** task_metrics::pg_016: {"planner_ms": 3556.96, "sql_generator_ms": 2623.64, "executor_repair_ms": 126.35} (Task: pg_016)
- **[kpi_id]** gordura: 104 (Task: pg_017)
- **[kpi_id]** proteina: 105 (Task: pg_017)
- **[kpi_id]** preco_leite: 106 (Task: pg_017)
- **[solved_sql]** task_sql::pg_017: question=Mostre o valor mais recente dos atributos gordura, proteina e preco da tabela dado_complementar. || sql=SELECT DISTINCT ON (dc.atributo)
  dc.atributo,
  dc.value AS valor_mais_recente,
  dc.data_ref AS data_ref
FROM public.dado_complementar dc
WHERE dc.atributo IN ('gordura', 'proteina', 'preco')
ORDER BY dc.atributo, dc.data_ref DESC; (Task: pg_017)
- **[stage_metrics]** task_metrics::pg_017: {"planner_ms": 3156.8, "sql_generator_ms": 2499.8, "executor_repair_ms": 108.4} (Task: pg_017)
- **[farm_id]** Parousia: 1 (Task: pg_018)
- **[kpi_id]** Producao: 104 (Task: pg_018)
- **[solved_sql]** task_sql::pg_018: question=Mostre a soma mensal de Producao da fazenda Parousia. || sql=SELECT DATE_TRUNC('month', measure.date_record)::date AS mes, SUM(measure.value) AS soma_producao
FROM measure
JOIN kpi ON measure.id_kpi_mea = kpi.id
JOIN farm ON measure.farm_id = farm.id
WHERE kpi.name_kpi = 'Producao'
  AND farm.name = 'Parousia'
GROUP BY mes
ORDER BY mes; (Task: pg_018)
- **[stage_metrics]** task_metrics::pg_018: {"planner_ms": 3610.94, "sql_generator_ms": 2942.87, "executor_repair_ms": 112.75} (Task: pg_018)
- **[kpi_id]** Producao: 104 (Task: pg_019)
- **[solved_sql]** task_sql::pg_019: question=Pela view mensal, mostre a soma de Producao por lote em fevereiro de 2026. || sql=SELECT measure.value, measure.date_record, lote.name AS lote_name
FROM measure
JOIN kpi ON measure.id_kpi_mea = kpi.id
JOIN lote ON measure.lote_id = lote.id
WHERE kpi.name_kpi = 'Producao'
  AND DATE_TRUNC('month', measure.date_record)::date = '2026-02-01'
LIMIT 5; (Task: pg_019)
- **[stage_metrics]** task_metrics::pg_019: {"planner_ms": 3712.83, "sql_generator_ms": 4269.58, "executor_repair_ms": 121.67} (Task: pg_019)
- **[kpi_id]** Producao: 104 (Task: pg_020)
- **[farm_id]** Parousia: 1 (Task: pg_020)
- **[solved_sql]** task_sql::pg_020: question=Pela view enriquecida, mostre a media de quality_score de Producao por lote na fazenda Parousia entre janeiro e fevereiro de 2026. || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_quality_score_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_020)
- **[stage_metrics]** task_metrics::pg_020: {"planner_ms": 4096.54, "sql_generator_ms": 4524.67, "executor_repair_ms": 113.05} (Task: pg_020)
- **[farm_id]** Parousia: 1 (Task: pg_001)
- **[kpi_id]** Producao: 104 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Mostre a produção total da fazenda Parousia em 2026. || sql=SELECT SUM(m.value) AS producao_total_2026
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 3813.92, "sql_generator_ms": 4340.13, "executor_repair_ms": 118.0} (Task: pg_001)
- **[kpi_id]** Producao: 104 (Task: pg_002)
- **[farm_id]** Parousia: 1 (Task: pg_002)
- **[solved_sql]** task_sql::pg_002: question=Mostre a produção total da fazenda Parousia em janeiro de 2026. || sql=SELECT SUM(m.value) AS total_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'; (Task: pg_002)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 3865.75, "sql_generator_ms": 4554.56, "executor_repair_ms": 168.04} (Task: pg_002)
- **[farm_id]** Parousia: 1 (Task: pg_003)
- **[kpi_id]** Producao: 104 (Task: pg_003)
- **[solved_sql]** task_sql::pg_003: question=Mostre a media de producao por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_003)
- **[stage_metrics]** task_metrics::pg_003: {"planner_ms": 4424.92, "sql_generator_ms": 3002.17, "executor_repair_ms": 113.63} (Task: pg_003)
- **[kpi_id]** Producao: 104 (Task: pg_004)
- **[farm_id]** Parousia: 1 (Task: pg_004)
- **[solved_sql]** task_sql::pg_004: question=Mostre a producao mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS producao_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
ORDER BY l.id, m.date_record DESC; (Task: pg_004)
- **[stage_metrics]** task_metrics::pg_004: {"planner_ms": 3549.9, "sql_generator_ms": 2820.9, "executor_repair_ms": 120.1} (Task: pg_004)
- **[farm_id]** Parousia: 1 (Task: pg_005)
- **[kpi_id]** Producao: 104 (Task: pg_005)
- **[solved_sql]** task_sql::pg_005: question=Mostre a produção total da fazenda Parousia em fevereiro de 2026. || sql=SELECT SUM(m.value) AS producao_total
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_005)
- **[stage_metrics]** task_metrics::pg_005: {"planner_ms": 3541.96, "sql_generator_ms": 2750.55, "executor_repair_ms": 114.44} (Task: pg_005)
- **[farm_id]** Parousia: 1 (Task: pg_006)
- **[kpi_id]** consumo_medio: 107 (Task: pg_006)
- **[solved_sql]** task_sql::pg_006: question=Qual lote teve a maior media de consumo_medio na fazenda Parousia em fevereiro de 2026? || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_consumo_medio_fev
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'consumo_medio'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY media_consumo_medio_fev DESC
LIMIT 1; (Task: pg_006)
- **[stage_metrics]** task_metrics::pg_006: {"planner_ms": 4114.1, "sql_generator_ms": 3159.68, "executor_repair_ms": 111.19} (Task: pg_006)
- **[id_kpi_mea]** Feed Cost: 117 (Task: pg_007)
- **[farm_id]** Parousia: 1 (Task: pg_007)
- **[solved_sql]** task_sql::pg_007: question=Mostre a media de Feed Cost por lote na fazenda Parousia em janeiro de 2026. || sql=SELECT l.name AS lote_name, AVG(m.value) AS media_feed_cost
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Cost'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_007)
- **[stage_metrics]** task_metrics::pg_007: {"planner_ms": 4111.27, "sql_generator_ms": 4772.33, "executor_repair_ms": 119.96} (Task: pg_007)
- **[farm_id]** Parousia: 1 (Task: pg_008)
- **[lote_id]** Lote D: 20 (Task: pg_008)
- **[solved_sql]** task_sql::pg_008: question=Mostre o DEL mais recente do lote D da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  m.value AS metric,
  m.date_record AS data
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'DEL'
  AND l.name = 'Lote D'
ORDER BY l.id, m.date_record DESC; (Task: pg_008)
- **[stage_metrics]** task_metrics::pg_008: {"planner_ms": 3641.97, "sql_generator_ms": 2761.1, "executor_repair_ms": 114.78} (Task: pg_008)
- **[id_kpi_mea]** Feed Efficiency: 118 (Task: pg_009)
- **[farm_id]** Parousia: 1 (Task: pg_009)
- **[solved_sql]** task_sql::pg_009: question=Mostre a media de Feed Efficiency por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote, AVG(m.value) AS media_feed_efficiency
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Efficiency'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_009)
- **[stage_metrics]** task_metrics::pg_009: {"planner_ms": 4129.12, "sql_generator_ms": 4938.45, "executor_repair_ms": 115.75} (Task: pg_009)
- **[farm_id]** Parousia: 1 (Task: pg_010)
- **[lote_id]** Lote C: 19 (Task: pg_010)
- **[solved_sql]** task_sql::pg_010: question=Mostre o total de Marmitas do lote C da fazenda Parousia em janeiro e fevereiro de 2026. || sql=SELECT SUM(m.value) AS total_marmitas
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote C'
  AND k.name_kpi = 'Marmitas'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_010)
- **[stage_metrics]** task_metrics::pg_010: {"planner_ms": 4208.44, "sql_generator_ms": 5290.54, "executor_repair_llm_ms": 3079.96, "executor_repair_attempts": 2.0, "executor_repair_ms": 164.54} (Task: pg_010)
- **[kpi_id]** preco_leite: 106 (Task: pg_011)
- **[farm_id]** Parousia: 1 (Task: pg_011)
- **[solved_sql]** task_sql::pg_011: question=Mostre o preco_leite mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS preco_leite_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'preco_leite'
ORDER BY l.id, m.date_record DESC; (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_011: {"planner_ms": 3614.92, "sql_generator_ms": 4850.09, "executor_repair_ms": 119.12} (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_012: {"planner_ms": 3532.89, "sql_generator_ms": 6303.92, "executor_repair_llm_ms": 3132.09, "executor_repair_attempts": 2.0, "executor_repair_ms": 6290.41} (Task: pg_012)
- **[kpi_id]** fat: 104 (Task: pg_013)
- **[kpi_id]** pro: 105 (Task: pg_013)
- **[farm_id]** Parousia: 1 (Task: pg_013)
- **[solved_sql]** task_sql::pg_013: question=Mostre as medias de gordura (fat) e proteina (pro) por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote,
       AVG(CASE WHEN k.name_kpi = 'fat' THEN m.value END) AS media_gordura_fev,
       AVG(CASE WHEN k.name_kpi = 'pro' THEN m.value END) AS media_proteina_fev
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi IN ('fat', 'pro')
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_013: {"planner_ms": 4371.54, "sql_generator_ms": 3395.17, "executor_repair_ms": 116.24} (Task: pg_013)
- **[KPI]** Total Feed Cost: 12345.67 (Task: pg_014)
- **[farm_id]** Parousia: 1 (Task: pg_014)
- **[solved_sql]** task_sql::pg_014: question=Liste os 3 maiores valores de Total Feed Cost da fazenda Parousia em fevereiro de 2026. || sql=SELECT m.value, f.name AS farm_name, k.name_kpi, l.name AS lote_name, m.date_record
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Total Feed Cost'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
LIMIT 5; (Task: pg_014)
- **[stage_metrics]** task_metrics::pg_014: {"planner_ms": 4561.46, "sql_generator_ms": 5013.3, "executor_repair_ms": 114.41} (Task: pg_014)
- **[KPI]** Producao: 104 (Task: pg_015)
- **[Farm]** Parousia: 1 (Task: pg_015)
- **[Lote]** Lote A: 17 (Task: pg_015)
- **[Lote]** Lote B: 18 (Task: pg_015)
- **[solved_sql]** task_sql::pg_015: question=Qual a diferenca da producao total entre Lote A e Lote B na fazenda Parousia em fevereiro de 2026 (A menos B)? || sql=WITH prod AS (
  SELECT l.name AS lote,
         SUM(m.value) AS soma_producao
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  JOIN public.lote l ON l.id = m.lote_id
  WHERE f.name = 'Parousia'
    AND k.name_kpi = 'Producao'
    AND l.name IN ('Lote A', 'Lote B')
    AND m.date_record >= DATE '2026-02-01'
    AND m.date_record < DATE '2026-03-01'
  GROUP BY l.name
)
SELECT (SELECT soma_producao FROM prod WHERE lote = 'Lote A') -
       (SELECT soma_producao FROM prod WHERE lote = 'Lote B') AS diferenca_a_menos_b; (Task: pg_015)
- **[stage_metrics]** task_metrics::pg_015: {"planner_ms": 4382.73, "sql_generator_ms": 3661.27, "executor_repair_llm_ms": 3379.91, "executor_repair_attempts": 2.0, "executor_repair_ms": 6989.0} (Task: pg_015)
- **[KPI]** Producao: 104 (Task: pg_016)
- **[Farm]** Parousia: 1 (Task: pg_016)
- **[solved_sql]** task_sql::pg_016: question=Quantas medicoes de Producao existem por lote na fazenda Parousia? || sql=SELECT l.name AS lote,
       COUNT(m.id) AS quantidade_medicoes
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
GROUP BY l.name
ORDER BY l.name; (Task: pg_016)
- **[stage_metrics]** task_metrics::pg_016: {"planner_ms": 3797.62, "sql_generator_ms": 2748.38, "executor_repair_ms": 117.0} (Task: pg_016)
- **[kpi_id]** gordura: 104 (Task: pg_017)
- **[kpi_id]** proteina: 105 (Task: pg_017)
- **[kpi_id]** preco_leite: 106 (Task: pg_017)
- **[solved_sql]** task_sql::pg_017: question=Mostre o valor mais recente dos atributos gordura, proteina e preco da tabela dado_complementar. || sql=SELECT DISTINCT ON (dc.atributo)
  dc.atributo,
  dc.value AS valor_mais_recente,
  dc.data_ref AS data_ref
FROM public.dado_complementar dc
WHERE dc.atributo IN ('gordura', 'proteina', 'preco')
ORDER BY dc.atributo, dc.data_ref DESC; (Task: pg_017)
- **[stage_metrics]** task_metrics::pg_017: {"planner_ms": 3161.23, "sql_generator_ms": 2517.44, "executor_repair_ms": 99.75} (Task: pg_017)
- **[Farm]** Parousia: 1 (Task: pg_018)
- **[KPI]** Producao: 104 (Task: pg_018)
- **[solved_sql]** task_sql::pg_018: question=Mostre a soma mensal de Producao da fazenda Parousia. || sql=SELECT DATE_TRUNC('month', m.date_record)::date AS mes,
       SUM(m.value) AS soma_producao
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN farm f ON f.id = m.farm_id
WHERE k.name_kpi = 'Producao'
  AND f.name = 'Parousia'
GROUP BY mes
ORDER BY mes; (Task: pg_018)
- **[stage_metrics]** task_metrics::pg_018: {"planner_ms": 3596.86, "sql_generator_ms": 2467.79, "executor_repair_ms": 105.25} (Task: pg_018)
- **[KPI]** Producao: 104 (Task: pg_019)
- **[solved_sql]** task_sql::pg_019: question=Pela view mensal, mostre a soma de Producao por lote em fevereiro de 2026. || sql=SELECT l.name AS lote,
       DATE_TRUNC('month', m.date_record)::date AS mes,
       SUM(m.value) AS soma_producao
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE k.name_kpi = 'Producao'
  AND DATE_TRUNC('month', m.date_record)::date = '2026-02-01'
GROUP BY l.name, mes
ORDER BY l.name; (Task: pg_019)
- **[stage_metrics]** task_metrics::pg_019: {"planner_ms": 4034.36, "sql_generator_ms": 4354.06, "executor_repair_llm_ms": 2587.12, "executor_repair_attempts": 1.0, "executor_repair_ms": 2754.89} (Task: pg_019)
- **[KPI]** Producao: 104 (Task: pg_020)
- **[Farm]** Parousia: 1 (Task: pg_020)
- **[solved_sql]** task_sql::pg_020: question=Pela view enriquecida, mostre a media de quality_score de Producao por lote na fazenda Parousia entre janeiro e fevereiro de 2026. || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_quality_score_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_020)
- **[stage_metrics]** task_metrics::pg_020: {"planner_ms": 4129.88, "sql_generator_ms": 4838.88, "executor_repair_ms": 115.39} (Task: pg_020)
- **[Farm]** Parousia: 1 (Task: pg_001)
- **[KPI]** Producao: 104 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Mostre a produção total da fazenda Parousia em 2026. || sql=SELECT SUM(m.value) AS producao_total
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 3634.52, "sql_generator_ms": 4061.81, "executor_repair_ms": 114.25} (Task: pg_001)
- **[KPI]** Producao: 104 (Task: pg_002)
- **[Farm]** Parousia: 1 (Task: pg_002)
- **[solved_sql]** task_sql::pg_002: question=Mostre a produção total da fazenda Parousia em janeiro de 2026. || sql=SELECT SUM(m.value) AS total_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'; (Task: pg_002)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 3849.22, "sql_generator_ms": 4602.67, "executor_repair_ms": 177.42} (Task: pg_002)
- **[Farm]** Parousia: 1 (Task: pg_003)
- **[KPI]** Producao: 104 (Task: pg_003)
- **[solved_sql]** task_sql::pg_003: question=Mostre a media de producao por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT lote.name AS lote, AVG(measure.value) AS media_producao
FROM measure
JOIN farm ON farm.id = measure.farm_id
JOIN lote ON lote.id = measure.lote_id
JOIN kpi ON kpi.id = measure.id_kpi_mea
WHERE kpi.name_kpi = 'Producao'
  AND farm.name = 'Parousia'
  AND measure.date_record >= DATE '2026-02-01'
  AND measure.date_record < DATE '2026-03-01'
GROUP BY lote.name
ORDER BY lote.name; (Task: pg_003)
- **[stage_metrics]** task_metrics::pg_003: {"planner_ms": 4022.43, "sql_generator_ms": 4861.06, "executor_repair_ms": 112.96} (Task: pg_003)
- **[KPI]** Producao: 104 (Task: pg_004)
- **[Farm]** Parousia: 1 (Task: pg_004)
- **[solved_sql]** task_sql::pg_004: question=Mostre a producao mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS producao_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
ORDER BY l.id, m.date_record DESC; (Task: pg_004)
- **[stage_metrics]** task_metrics::pg_004: {"planner_ms": 3580.53, "sql_generator_ms": 4604.7, "executor_repair_ms": 125.34} (Task: pg_004)
- **[Farm]** Parousia: 1 (Task: pg_005)
- **[KPI]** Producao: 104 (Task: pg_005)
- **[solved_sql]** task_sql::pg_005: question=Mostre a produção total da fazenda Parousia em fevereiro de 2026. || sql=SELECT SUM(m.value) AS total_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_005)
- **[stage_metrics]** task_metrics::pg_005: {"planner_ms": 3663.93, "sql_generator_ms": 4379.18, "executor_repair_ms": 113.64} (Task: pg_005)
- **[Farm]** Parousia: 1 (Task: pg_006)
- **[KPI]** consumo_medio: 107 (Task: pg_006)
- **[solved_sql]** task_sql::pg_006: question=Qual lote teve a maior media de consumo_medio na fazenda Parousia em fevereiro de 2026? || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_consumo_medio_fev
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'consumo_medio'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY media_consumo_medio_fev DESC
LIMIT 1; (Task: pg_006)
- **[stage_metrics]** task_metrics::pg_006: {"planner_ms": 3870.33, "sql_generator_ms": 3118.61, "executor_repair_ms": 105.41} (Task: pg_006)
- **[KPI]** Feed Cost: 118 (Task: pg_007)
- **[Farm]** Parousia: 1 (Task: pg_007)
- **[solved_sql]** task_sql::pg_007: question=Mostre a media de Feed Cost por lote na fazenda Parousia em janeiro de 2026. || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_feed_cost
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Cost'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_007)
- **[stage_metrics]** task_metrics::pg_007: {"planner_ms": 3930.99, "sql_generator_ms": 3052.45, "executor_repair_ms": 107.46} (Task: pg_007)
- **[Farm]** Parousia: 1 (Task: pg_008)
- **[Lote]** Lote D: 20 (Task: pg_008)
- **[solved_sql]** task_sql::pg_008: question=Mostre o DEL mais recente do lote D da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  m.value AS metric,
  m.date_record AS data
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'DEL'
  AND l.name = 'Lote D'
ORDER BY l.id, m.date_record DESC; (Task: pg_008)
- **[stage_metrics]** task_metrics::pg_008: {"planner_ms": 3576.14, "sql_generator_ms": 2786.18, "executor_repair_ms": 100.35} (Task: pg_008)
- **[KPI]** Feed Efficiency: 108 (Task: pg_009)
- **[Farm]** Parousia: 1 (Task: pg_009)
- **[solved_sql]** task_sql::pg_009: question=Mostre a media de Feed Efficiency por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_feed_efficiency
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Efficiency'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_009)
- **[stage_metrics]** task_metrics::pg_009: {"planner_ms": 4238.7, "sql_generator_ms": 3117.04, "executor_repair_ms": 113.56} (Task: pg_009)
- **[Farm]** Parousia: 1 (Task: pg_010)
- **[Lote]** Lote C: 19 (Task: pg_010)
- **[solved_sql]** task_sql::pg_010: question=Mostre o total de Marmitas do lote C da fazenda Parousia em janeiro e fevereiro de 2026. || sql=SELECT SUM(m.value) AS total_marmitas
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote C'
  AND k.name_kpi = 'Marmitas'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'; (Task: pg_010)
- **[stage_metrics]** task_metrics::pg_010: {"planner_ms": 4124.76, "sql_generator_ms": 2988.61, "executor_repair_llm_ms": 3105.5, "executor_repair_attempts": 2.0, "executor_repair_ms": 106.48} (Task: pg_010)
- **[KPI]** preco_leite: 106 (Task: pg_011)
- **[Farm]** Parousia: 1 (Task: pg_011)
- **[solved_sql]** task_sql::pg_011: question=Mostre o preco_leite mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS preco_leite_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'preco_leite'
ORDER BY l.id, m.date_record DESC; (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_011: {"planner_ms": 3638.51, "sql_generator_ms": 4854.86, "executor_repair_ms": 122.68} (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_012: {"planner_ms": 3505.19, "sql_generator_ms": 5149.01, "executor_repair_llm_ms": 2820.64, "executor_repair_attempts": 2.0, "executor_repair_ms": 5735.79} (Task: pg_012)
- **[KPI]** fat: 104 (Task: pg_013)
- **[KPI]** pro: 105 (Task: pg_013)
- **[Farm]** Parousia: 1 (Task: pg_013)
- **[solved_sql]** task_sql::pg_013: question=Mostre as medias de gordura (fat) e proteina (pro) por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote,
       AVG(CASE WHEN k.name_kpi = 'fat' THEN m.value END) AS media_gordura_fev,
       AVG(CASE WHEN k.name_kpi = 'pro' THEN m.value END) AS media_proteina_fev
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi IN ('fat', 'pro')
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_013: {"planner_ms": 4579.14, "sql_generator_ms": 5490.59, "executor_repair_ms": 115.64} (Task: pg_013)
- **[KPI]** Total Feed Cost: 106 (Task: pg_014)
- **[Farm]** Parousia: 1 (Task: pg_014)
- **[solved_sql]** task_sql::pg_014: question=Liste os 3 maiores valores de Total Feed Cost da fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote,
       m.date_record AS data,
       m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Total Feed Cost'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
ORDER BY m.value DESC, m.date_record DESC
LIMIT 3; (Task: pg_014)
- **[stage_metrics]** task_metrics::pg_014: {"planner_ms": 4234.28, "sql_generator_ms": 3102.92, "executor_repair_ms": 112.11} (Task: pg_014)
- **[KPI]** Producao: 104 (Task: pg_015)
- **[Farm]** Parousia: 1 (Task: pg_015)
- **[Lote]** Lote A: 17 (Task: pg_015)
- **[Lote]** Lote B: 18 (Task: pg_015)
- **[solved_sql]** task_sql::pg_015: question=Qual a diferenca da producao total entre Lote A e Lote B na fazenda Parousia em fevereiro de 2026 (A menos B)? || sql=WITH prod AS (
  SELECT l.name AS lote,
         SUM(m.value) AS soma_producao
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  JOIN public.lote l ON l.id = m.lote_id
  WHERE f.name = 'Parousia'
    AND k.name_kpi = 'Producao'
    AND l.name IN ('Lote A', 'Lote B')
    AND m.date_record >= DATE '2026-02-01'
    AND m.date_record < DATE '2026-03-01'
  GROUP BY l.name
)
SELECT (SELECT soma_producao FROM prod WHERE lote = 'Lote A') - 
       (SELECT soma_producao FROM prod WHERE lote = 'Lote B') AS diferenca_a_menos_b; (Task: pg_015)
- **[stage_metrics]** task_metrics::pg_015: {"planner_ms": 4663.85, "sql_generator_ms": 3675.82, "executor_repair_llm_ms": 3417.08, "executor_repair_attempts": 2.0, "executor_repair_ms": 7054.84} (Task: pg_015)
- **[KPI]** Producao: 104 (Task: pg_016)
- **[Farm]** Parousia: 1 (Task: pg_016)
- **[solved_sql]** task_sql::pg_016: question=Quantas medicoes de Producao existem por lote na fazenda Parousia? || sql=SELECT l.name AS lote,
       COUNT(*) AS quantidade_medicoes_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
GROUP BY l.name
ORDER BY l.name; (Task: pg_016)
- **[stage_metrics]** task_metrics::pg_016: {"planner_ms": 3610.14, "sql_generator_ms": 2678.88, "executor_repair_ms": 98.04} (Task: pg_016)
- **[KPI]** gordura: 104 (Task: pg_017)
- **[KPI]** proteina: 105 (Task: pg_017)
- **[KPI]** preco_leite: 106 (Task: pg_017)
- **[solved_sql]** task_sql::pg_017: question=Mostre o valor mais recente dos atributos gordura, proteina e preco da tabela dado_complementar. || sql=SELECT DISTINCT ON (dc.atributo)
  dc.atributo,
  dc.value AS valor_mais_recente,
  dc.data_ref AS data_ref
FROM public.dado_complementar dc
WHERE dc.atributo IN ('gordura', 'proteina', 'preco')
ORDER BY dc.atributo, dc.data_ref DESC; (Task: pg_017)
- **[stage_metrics]** task_metrics::pg_017: {"planner_ms": 3169.59, "sql_generator_ms": 2520.21, "executor_repair_ms": 111.18} (Task: pg_017)
- **[Farm]** Parousia: 1 (Task: pg_018)
- **[KPI]** Producao: 104 (Task: pg_018)
- **[solved_sql]** task_sql::pg_018: question=Mostre a soma mensal de Producao da fazenda Parousia. || sql=SELECT DATE_TRUNC('month', measure.date_record)::date AS mes, SUM(measure.value) AS soma_producao
FROM measure
JOIN kpi ON measure.id_kpi_mea = kpi.id
JOIN farm ON measure.farm_id = farm.id
WHERE kpi.name_kpi = 'Producao'
  AND farm.name = 'Parousia'
GROUP BY mes
ORDER BY mes; (Task: pg_018)
- **[stage_metrics]** task_metrics::pg_018: {"planner_ms": 3638.75, "sql_generator_ms": 2925.21, "executor_repair_ms": 111.56} (Task: pg_018)
- **[KPI]** Producao: 104 (Task: pg_019)
- **[Lote]** Lote A: 17 (Task: pg_019)
- **[Lote]** Lote B: 18 (Task: pg_019)
- **[Lote]** Lote C: 19 (Task: pg_019)
- **[solved_sql]** task_sql::pg_019: question=Pela view mensal, mostre a soma de Producao por lote em fevereiro de 2026. || sql=SELECT l.name AS lote,
       DATE_TRUNC('month', m.date_record)::date AS mes,
       SUM(m.value) AS soma_producao
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE k.name_kpi = 'Producao'
  AND DATE_TRUNC('month', m.date_record)::date = '2026-02-01'
GROUP BY l.name, mes
ORDER BY l.name, mes; (Task: pg_019)
- **[stage_metrics]** task_metrics::pg_019: {"planner_ms": 3854.07, "sql_generator_ms": 4800.93, "executor_repair_ms": 112.33} (Task: pg_019)
- **[KPI]** Producao: 104 (Task: pg_020)
- **[Farm]** Parousia: 1 (Task: pg_020)
- **[solved_sql]** task_sql::pg_020: question=Pela view enriquecida, mostre a media de quality_score de Producao por lote na fazenda Parousia entre janeiro e fevereiro de 2026. || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_quality_score_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_020)
- **[stage_metrics]** task_metrics::pg_020: {"planner_ms": 4121.21, "sql_generator_ms": 4774.07, "executor_repair_ms": 120.99} (Task: pg_020)
- **[Farm]** Parousia: 1 (Task: pg_001)
- **[KPI]** Producao: 104 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Mostre a produção total da fazenda Parousia em 2026. || sql=SELECT SUM(m.value) AS producao_total_2026
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 3563.1, "sql_generator_ms": 4292.98, "executor_repair_ms": 108.72} (Task: pg_001)
- **[KPI]** Producao: 104 (Task: pg_002)
- **[Farm]** Parousia: 1 (Task: pg_002)
- **[solved_sql]** task_sql::pg_002: question=Mostre a produção total da fazenda Parousia em janeiro de 2026. || sql=SELECT SUM(m.value) AS total_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'; (Task: pg_002)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 3673.12, "sql_generator_ms": 4337.33, "executor_repair_ms": 116.84} (Task: pg_002)
- **[Farm]** Parousia: 1 (Task: pg_003)
- **[KPI]** Producao: 104 (Task: pg_003)
- **[solved_sql]** task_sql::pg_003: question=Mostre a media de producao por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote, AVG(m.value) AS media_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'Producao'
  AND f.name = 'Parousia'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_003)
- **[stage_metrics]** task_metrics::pg_003: {"planner_ms": 4099.61, "sql_generator_ms": 5066.93, "executor_repair_ms": 116.05} (Task: pg_003)
- **[KPI]** Producao: 104 (Task: pg_004)
- **[Farm]** Parousia: 1 (Task: pg_004)
- **[solved_sql]** task_sql::pg_004: question=Mostre a producao mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS producao_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
ORDER BY l.id, m.date_record DESC; (Task: pg_004)
- **[stage_metrics]** task_metrics::pg_004: {"planner_ms": 3577.07, "sql_generator_ms": 4692.23, "executor_repair_ms": 116.71} (Task: pg_004)
- **[Farm]** Parousia: 1 (Task: pg_005)
- **[KPI]** Producao: 104 (Task: pg_005)
- **[solved_sql]** task_sql::pg_005: question=Mostre a produção total da fazenda Parousia em fevereiro de 2026. || sql=SELECT SUM(m.value) AS producao_total
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_005)
- **[stage_metrics]** task_metrics::pg_005: {"planner_ms": 3434.62, "sql_generator_ms": 2656.25, "executor_repair_ms": 123.87} (Task: pg_005)
- **[Farm]** Parousia: 1 (Task: pg_006)
- **[KPI]** consumo_medio: 107 (Task: pg_006)
- **[solved_sql]** task_sql::pg_006: question=Qual lote teve a maior media de consumo_medio na fazenda Parousia em fevereiro de 2026? || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_consumo_medio_fev
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'consumo_medio'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY media_consumo_medio_fev DESC
LIMIT 1; (Task: pg_006)
- **[stage_metrics]** task_metrics::pg_006: {"planner_ms": 3819.96, "sql_generator_ms": 5502.16, "executor_repair_ms": 121.48} (Task: pg_006)
- **[KPI]** Feed Cost: 117 (Task: pg_007)
- **[Farm]** Parousia: 1 (Task: pg_007)
- **[solved_sql]** task_sql::pg_007: question=Mostre a media de Feed Cost por lote na fazenda Parousia em janeiro de 2026. || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_feed_cost
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Cost'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_007)
- **[stage_metrics]** task_metrics::pg_007: {"planner_ms": 4092.13, "sql_generator_ms": 2997.93, "executor_repair_ms": 109.63} (Task: pg_007)
- **[Farm]** Parousia: 1 (Task: pg_008)
- **[Lote]** Lote D: 20 (Task: pg_008)
- **[solved_sql]** task_sql::pg_008: question=Mostre o DEL mais recente do lote D da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  m.value AS metric,
  m.date_record AS data
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'DEL'
  AND l.name = 'Lote D'
ORDER BY l.id, m.date_record DESC; (Task: pg_008)
- **[stage_metrics]** task_metrics::pg_008: {"planner_ms": 3449.57, "sql_generator_ms": 2776.48, "executor_repair_ms": 104.3} (Task: pg_008)
- **[KPI]** Feed Efficiency: 117 (Task: pg_009)
- **[Farm]** Parousia: 1 (Task: pg_009)
- **[solved_sql]** task_sql::pg_009: question=Mostre a media de Feed Efficiency por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_feed_efficiency
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Efficiency'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_009)
- **[stage_metrics]** task_metrics::pg_009: {"planner_ms": 4102.32, "sql_generator_ms": 3040.13, "executor_repair_ms": 109.18} (Task: pg_009)
- **[KPI]** Marmitas: 117 (Task: pg_010)
- **[Farm]** Parousia: 1 (Task: pg_010)
- **[Lote]** Lote C: 19 (Task: pg_010)
- **[solved_sql]** task_sql::pg_010: question=Mostre o total de Marmitas do lote C da fazenda Parousia em janeiro e fevereiro de 2026. || sql=SELECT SUM(m.value) AS total_marmitas
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote C'
  AND k.name_kpi = 'Marmitas'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_010)
- **[stage_metrics]** task_metrics::pg_010: {"planner_ms": 4069.13, "sql_generator_ms": 2857.76, "executor_repair_ms": 98.18} (Task: pg_010)
- **[KPI]** preco_leite: 106 (Task: pg_011)
- **[Farm]** Parousia: 1 (Task: pg_011)
- **[solved_sql]** task_sql::pg_011: question=Mostre o preco_leite mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS preco_leite_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'preco_leite'
ORDER BY l.id, m.date_record DESC; (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_011: {"planner_ms": 3597.94, "sql_generator_ms": 4793.65, "executor_repair_ms": 107.83} (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_012: {"planner_ms": 3386.58, "sql_generator_ms": 5099.89, "executor_repair_ms": 61.29} (Task: pg_012)
- **[KPI]** fat: 104 (Task: pg_013)
- **[KPI]** pro: 105 (Task: pg_013)
- **[Farm]** Parousia: 1 (Task: pg_013)
- **[solved_sql]** task_sql::pg_013: question=Mostre as medias de gordura (fat) e proteina (pro) por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote,
       AVG(CASE WHEN k.name_kpi = 'fat' THEN m.value END) AS media_gordura_fev,
       AVG(CASE WHEN k.name_kpi = 'pro' THEN m.value END) AS media_proteina_fev
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi IN ('fat', 'pro')
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_013: {"planner_ms": 4520.71, "sql_generator_ms": 5248.46, "executor_repair_ms": 113.4} (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_014: {"planner_ms": 3827.85, "sql_generator_ms": 3047.35, "executor_repair_ms": 64.8} (Task: pg_014)
- **[KPI]** Producao: 104 (Task: pg_015)
- **[Farm]** Parousia: 1 (Task: pg_015)
- **[Lote]** Lote A: 17 (Task: pg_015)
- **[Lote]** Lote B: 18 (Task: pg_015)
- **[solved_sql]** task_sql::pg_015: question=Qual a diferenca da producao total entre Lote A e Lote B na fazenda Parousia em fevereiro de 2026 (A menos B)? || sql=WITH prod AS (
  SELECT l.name AS lote,
         SUM(m.value) AS soma_producao
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  JOIN public.lote l ON l.id = m.lote_id
  WHERE f.name = 'Parousia'
    AND k.name_kpi = 'Producao'
    AND l.name IN ('Lote A', 'Lote B')
    AND m.date_record >= DATE '2026-02-01'
    AND m.date_record < DATE '2026-03-01'
  GROUP BY l.name
)
SELECT MAX(CASE WHEN lote = 'Lote A' THEN soma_producao END)
       - MAX(CASE WHEN lote = 'Lote B' THEN soma_producao END) AS diferenca_producao
FROM prod; (Task: pg_015)
- **[stage_metrics]** task_metrics::pg_015: {"planner_ms": 4673.73, "sql_generator_ms": 5135.82, "executor_repair_ms": 108.65} (Task: pg_015)
- **[KPI]** Producao: 104 (Task: pg_016)
- **[Farm]** Parousia: 1 (Task: pg_016)
- **[solved_sql]** task_sql::pg_016: question=Quantas medicoes de Producao existem por lote na fazenda Parousia? || sql=SELECT l.name AS lote,
       COUNT(*) AS count_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
GROUP BY l.name
ORDER BY l.name; (Task: pg_016)
- **[stage_metrics]** task_metrics::pg_016: {"planner_ms": 3441.79, "sql_generator_ms": 2624.02, "executor_repair_ms": 104.46} (Task: pg_016)
- **[stage_metrics]** task_metrics::pg_017: {"planner_ms": 2991.5, "sql_generator_ms": 2367.24, "executor_repair_ms": 61.45} (Task: pg_017)
- **[KPI]** Producao: 104 (Task: pg_018)
- **[Farm]** Parousia: 1 (Task: pg_018)
- **[solved_sql]** task_sql::pg_018: question=Mostre a soma mensal de Producao da fazenda Parousia. || sql=SELECT DATE_TRUNC('month', m.date_record)::date AS mes,
       SUM(m.value) AS soma_producao
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN farm f ON f.id = m.farm_id
WHERE k.name_kpi = 'Producao'
  AND f.name = 'Parousia'
GROUP BY mes
ORDER BY mes; (Task: pg_018)
- **[stage_metrics]** task_metrics::pg_018: {"planner_ms": 3523.55, "sql_generator_ms": 2545.56, "executor_repair_ms": 109.4} (Task: pg_018)
- **[KPI]** Producao: 104 (Task: pg_019)
- **[Lote]** Lote A: 17 (Task: pg_019)
- **[Lote]** Lote B: 18 (Task: pg_019)
- **[Lote]** Lote C: 19 (Task: pg_019)
- **[solved_sql]** task_sql::pg_019: question=Pela view mensal, mostre a soma de Producao por lote em fevereiro de 2026. || sql=SELECT l.name AS lote,
       DATE_TRUNC('month', m.date_record)::date AS mes,
       SUM(m.value) AS soma_producao
FROM measure m
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'Producao'
  AND DATE_TRUNC('month', m.date_record)::date = '2026-02-01'
GROUP BY l.name, mes
ORDER BY l.name, mes; (Task: pg_019)
- **[stage_metrics]** task_metrics::pg_019: {"planner_ms": 3685.29, "sql_generator_ms": 2765.59, "executor_repair_ms": 114.21} (Task: pg_019)
- **[KPI]** Producao: 104 (Task: pg_020)
- **[Farm]** Parousia: 1 (Task: pg_020)
- **[solved_sql]** task_sql::pg_020: question=Pela view enriquecida, mostre a media de quality_score de Producao por lote na fazenda Parousia entre janeiro e fevereiro de 2026. || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_quality_score_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_020)
- **[stage_metrics]** task_metrics::pg_020: {"planner_ms": 3990.13, "sql_generator_ms": 4924.04, "executor_repair_ms": 118.39} (Task: pg_020)
- **[Farm]** Parousia: 1 (Task: pg_001)
- **[KPI]** Producao: 104 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Mostre a produção total da fazenda Parousia em 2026. || sql=SELECT SUM(m.value) AS producao_total_2026
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 3821.06, "sql_generator_ms": 4185.81, "executor_repair_ms": 111.24} (Task: pg_001)
- **[KPI]** Producao: 104 (Task: pg_002)
- **[Farm]** Parousia: 1 (Task: pg_002)
- **[solved_sql]** task_sql::pg_002: question=Mostre a produção total da fazenda Parousia em janeiro de 2026. || sql=SELECT SUM(m.value) AS total_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'; (Task: pg_002)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 3842.29, "sql_generator_ms": 4373.49, "executor_repair_ms": 114.37} (Task: pg_002)
- **[Farm]** Parousia: 1 (Task: pg_003)
- **[KPI]** Producao: 104 (Task: pg_003)
- **[solved_sql]** task_sql::pg_003: question=Mostre a media de producao por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote, AVG(m.value) AS media_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'Producao'
  AND f.name = 'Parousia'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_003)
- **[stage_metrics]** task_metrics::pg_003: {"planner_ms": 4024.52, "sql_generator_ms": 4955.88, "executor_repair_ms": 111.37} (Task: pg_003)
- **[KPI]** Producao: 104 (Task: pg_004)
- **[Farm]** Parousia: 1 (Task: pg_004)
- **[solved_sql]** task_sql::pg_004: question=Mostre a producao mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS producao_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
ORDER BY l.id, m.date_record DESC; (Task: pg_004)
- **[stage_metrics]** task_metrics::pg_004: {"planner_ms": 3554.7, "sql_generator_ms": 4701.08, "executor_repair_ms": 120.2} (Task: pg_004)
- **[Farm]** Parousia: 1 (Task: pg_005)
- **[KPI]** Producao: 104 (Task: pg_005)
- **[solved_sql]** task_sql::pg_005: question=Mostre a produção total da fazenda Parousia em fevereiro de 2026. || sql=SELECT SUM(m.value) AS total_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_005)
- **[stage_metrics]** task_metrics::pg_005: {"planner_ms": 3641.4, "sql_generator_ms": 2722.32, "executor_repair_llm_ms": 2521.19, "executor_repair_attempts": 2.0, "executor_repair_ms": 109.54} (Task: pg_005)
- **[Farm]** Parousia: 1 (Task: pg_006)
- **[KPI]** consumo_medio: 107 (Task: pg_006)
- **[solved_sql]** task_sql::pg_006: question=Qual lote teve a maior media de consumo_medio na fazenda Parousia em fevereiro de 2026? || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_consumo_medio_fev
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'consumo_medio'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY media_consumo_medio_fev DESC
LIMIT 1; (Task: pg_006)
- **[stage_metrics]** task_metrics::pg_006: {"planner_ms": 3871.17, "sql_generator_ms": 5660.03, "executor_repair_ms": 103.1} (Task: pg_006)
- **[KPI]** Feed Cost: 118 (Task: pg_007)
- **[Farm]** Parousia: 1 (Task: pg_007)
- **[solved_sql]** task_sql::pg_007: question=Mostre a media de Feed Cost por lote na fazenda Parousia em janeiro de 2026. || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_feed_cost
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Cost'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_007)
- **[stage_metrics]** task_metrics::pg_007: {"planner_ms": 4042.34, "sql_generator_ms": 3019.27, "executor_repair_ms": 117.21} (Task: pg_007)
- **[KPI]** DEL: 104 (Task: pg_008)
- **[Farm]** Parousia: 1 (Task: pg_008)
- **[Lote]** Lote D: 20 (Task: pg_008)
- **[solved_sql]** task_sql::pg_008: question=Mostre o DEL mais recente do lote D da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  m.value AS metric,
  m.date_record AS data
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'DEL'
  AND l.name = 'Lote D'
ORDER BY l.id, m.date_record DESC; (Task: pg_008)
- **[stage_metrics]** task_metrics::pg_008: {"planner_ms": 3448.71, "sql_generator_ms": 2744.58, "executor_repair_ms": 114.24} (Task: pg_008)
- **[KPI]** Feed Efficiency: 108 (Task: pg_009)
- **[Farm]** Parousia: 1 (Task: pg_009)
- **[solved_sql]** task_sql::pg_009: question=Mostre a media de Feed Efficiency por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote, AVG(m.value) AS media_feed_efficiency
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Efficiency'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_009)
- **[stage_metrics]** task_metrics::pg_009: {"planner_ms": 4067.19, "sql_generator_ms": 4863.16, "executor_repair_ms": 125.84} (Task: pg_009)
- **[KPI]** Marmitas: 117 (Task: pg_010)
- **[Farm]** Parousia: 1 (Task: pg_010)
- **[Lote]** Lote C: 19 (Task: pg_010)
- **[solved_sql]** task_sql::pg_010: question=Mostre o total de Marmitas do lote C da fazenda Parousia em janeiro e fevereiro de 2026. || sql=SELECT SUM(m.value) AS total_marmitas
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote C'
  AND k.name_kpi = 'Marmitas'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'; (Task: pg_010)
- **[stage_metrics]** task_metrics::pg_010: {"planner_ms": 4060.37, "sql_generator_ms": 2973.02, "executor_repair_ms": 108.69} (Task: pg_010)
- **[KPI]** preco_leite: 106 (Task: pg_011)
- **[Farm]** Parousia: 1 (Task: pg_011)
- **[solved_sql]** task_sql::pg_011: question=Mostre o preco_leite mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS preco_leite_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'preco_leite'
ORDER BY l.id, m.date_record DESC; (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_011: {"planner_ms": 3583.66, "sql_generator_ms": 4788.39, "executor_repair_ms": 116.78} (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_012: {"planner_ms": 3398.85, "sql_generator_ms": 5102.36, "executor_repair_ms": 61.82} (Task: pg_012)
- **[KPI]** fat: 104 (Task: pg_013)
- **[KPI]** pro: 105 (Task: pg_013)
- **[Farm]** Parousia: 1 (Task: pg_013)
- **[solved_sql]** task_sql::pg_013: question=Mostre as medias de gordura (fat) e proteina (pro) por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote,
       AVG(CASE WHEN k.name_kpi = 'fat' THEN m.value END) AS media_gordura_fev,
       AVG(CASE WHEN k.name_kpi = 'pro' THEN m.value END) AS media_proteina_fev
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi IN ('fat', 'pro')
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_013: {"planner_ms": 4450.58, "sql_generator_ms": 5516.16, "executor_repair_ms": 125.71} (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_014: {"planner_ms": 3929.47, "sql_generator_ms": 3077.6, "executor_repair_ms": 59.03} (Task: pg_014)
- **[KPI]** Producao: 104 (Task: pg_015)
- **[Farm]** Parousia: 1 (Task: pg_015)
- **[Lote]** Lote A: 17 (Task: pg_015)
- **[Lote]** Lote B: 18 (Task: pg_015)
- **[solved_sql]** task_sql::pg_015: question=Qual a diferenca da producao total entre Lote A e Lote B na fazenda Parousia em fevereiro de 2026 (A menos B)? || sql=WITH prod AS (
  SELECT l.name AS lote,
         SUM(m.value) AS soma_producao
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  JOIN public.lote l ON l.id = m.lote_id
  WHERE f.name = 'Parousia'
    AND k.name_kpi = 'Producao'
    AND l.name IN ('Lote A', 'Lote B')
    AND m.date_record >= DATE '2026-02-01'
    AND m.date_record < DATE '2026-03-01'
  GROUP BY l.name
)
SELECT (SELECT soma_producao FROM prod WHERE lote = 'Lote A') - 
       (SELECT soma_producao FROM prod WHERE lote = 'Lote B') AS diferenca_a_menos_b; (Task: pg_015)
- **[stage_metrics]** task_metrics::pg_015: {"planner_ms": 4535.45, "sql_generator_ms": 3660.09, "executor_repair_llm_ms": 3371.77, "executor_repair_attempts": 2.0, "executor_repair_ms": 6981.54} (Task: pg_015)
- **[KPI]** Producao: 104 (Task: pg_016)
- **[Farm]** Parousia: 1 (Task: pg_016)
- **[solved_sql]** task_sql::pg_016: question=Quantas medicoes de Producao existem por lote na fazenda Parousia? || sql=SELECT l.name AS lote,
       COUNT(*) AS count_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
GROUP BY l.name
ORDER BY l.name; (Task: pg_016)
- **[stage_metrics]** task_metrics::pg_016: {"planner_ms": 3448.89, "sql_generator_ms": 2620.05, "executor_repair_ms": 120.92} (Task: pg_016)
- **[stage_metrics]** task_metrics::pg_017: {"planner_ms": 3381.03, "sql_generator_ms": 2507.52, "executor_repair_ms": 61.52} (Task: pg_017)
- **[Farm]** Parousia: 1 (Task: pg_018)
- **[KPI]** Producao: 104 (Task: pg_018)
- **[solved_sql]** task_sql::pg_018: question=Mostre a soma mensal de Producao da fazenda Parousia. || sql=SELECT DATE_TRUNC('month', measure.date_record)::date AS mes,
       SUM(measure.value) AS soma_producao
FROM measure
JOIN kpi ON measure.id_kpi_mea = kpi.id
JOIN farm ON measure.farm_id = farm.id
WHERE kpi.name_kpi = 'Producao'
  AND farm.name = 'Parousia'
GROUP BY mes
ORDER BY mes; (Task: pg_018)
- **[stage_metrics]** task_metrics::pg_018: {"planner_ms": 3619.56, "sql_generator_ms": 2587.29, "executor_repair_ms": 103.74} (Task: pg_018)
- **[KPI]** Producao: 104 (Task: pg_019)
- **[Lote]** Lote A: 17 (Task: pg_019)
- **[Lote]** Lote B: 18 (Task: pg_019)
- **[Lote]** Lote C: 19 (Task: pg_019)
- **[solved_sql]** task_sql::pg_019: question=Pela view mensal, mostre a soma de Producao por lote em fevereiro de 2026. || sql=SELECT l.name AS lote,
       DATE_TRUNC('month', m.date_record)::date AS mes,
       SUM(m.value) AS soma_producao
FROM measure m
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'Producao'
  AND DATE_TRUNC('month', m.date_record)::date = '2026-02-01'
GROUP BY l.name, mes
ORDER BY l.name, mes; (Task: pg_019)
- **[stage_metrics]** task_metrics::pg_019: {"planner_ms": 3886.19, "sql_generator_ms": 4754.98, "executor_repair_ms": 119.15} (Task: pg_019)
- **[KPI]** Producao: 104 (Task: pg_020)
- **[Farm]** Parousia: 1 (Task: pg_020)
- **[solved_sql]** task_sql::pg_020: question=Pela view enriquecida, mostre a media de quality_score de Producao por lote na fazenda Parousia entre janeiro e fevereiro de 2026. || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_quality_score_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_020)
- **[stage_metrics]** task_metrics::pg_020: {"planner_ms": 4151.71, "sql_generator_ms": 4540.31, "executor_repair_ms": 109.77} (Task: pg_020)
- **[Farm]** Parousia: 1 (Task: pg_001)
- **[KPI]** Producao: 104 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Mostre a produção total da fazenda Parousia em 2026. || sql=SELECT SUM(m.value) AS producao_total_2026
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 3812.23, "sql_generator_ms": 4360.39, "executor_repair_ms": 106.49} (Task: pg_001)
- **[KPI]** Producao: 104 (Task: pg_002)
- **[Farm]** Parousia: 1 (Task: pg_002)
- **[solved_sql]** task_sql::pg_002: question=Mostre a produção total da fazenda Parousia em janeiro de 2026. || sql=SELECT SUM(m.value) AS total_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'; (Task: pg_002)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 3856.05, "sql_generator_ms": 4609.07, "executor_repair_ms": 171.41} (Task: pg_002)
- **[Farm]** Parousia: 1 (Task: pg_003)
- **[KPI]** Producao: 104 (Task: pg_003)
- **[solved_sql]** task_sql::pg_003: question=Mostre a media de producao por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote, AVG(m.value) AS media_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'Producao'
  AND f.name = 'Parousia'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_003)
- **[stage_metrics]** task_metrics::pg_003: {"planner_ms": 4106.02, "sql_generator_ms": 5069.32, "executor_repair_ms": 125.81} (Task: pg_003)
- **[KPI]** Producao: 104 (Task: pg_004)
- **[Farm]** Parousia: 1 (Task: pg_004)
- **[solved_sql]** task_sql::pg_004: question=Mostre a producao mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS producao_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
ORDER BY l.id, m.date_record DESC; (Task: pg_004)
- **[stage_metrics]** task_metrics::pg_004: {"planner_ms": 3626.31, "sql_generator_ms": 2821.4, "executor_repair_ms": 121.11} (Task: pg_004)
- **[Farm]** Parousia: 1 (Task: pg_005)
- **[KPI]** Producao: 104 (Task: pg_005)
- **[solved_sql]** task_sql::pg_005: question=Mostre a produção total da fazenda Parousia em fevereiro de 2026. || sql=SELECT SUM(m.value) AS producao_total
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_005)
- **[stage_metrics]** task_metrics::pg_005: {"planner_ms": 3566.89, "sql_generator_ms": 2700.92, "executor_repair_ms": 108.64} (Task: pg_005)
- **[Farm]** Parousia: 1 (Task: pg_006)
- **[KPI]** consumo_medio: 107 (Task: pg_006)
- **[solved_sql]** task_sql::pg_006: question=Qual lote teve a maior media de consumo_medio na fazenda Parousia em fevereiro de 2026? || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_consumo_medio_fev
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'consumo_medio'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY media_consumo_medio_fev DESC
LIMIT 1; (Task: pg_006)
- **[stage_metrics]** task_metrics::pg_006: {"planner_ms": 3912.83, "sql_generator_ms": 5727.27, "executor_repair_ms": 115.36} (Task: pg_006)
- **[KPI]** Feed Cost: 118 (Task: pg_007)
- **[Farm]** Parousia: 1 (Task: pg_007)
- **[solved_sql]** task_sql::pg_007: question=Mostre a media de Feed Cost por lote na fazenda Parousia em janeiro de 2026. || sql=SELECT l.name AS lote, AVG(m.value) AS media_feed_cost
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Cost'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_007)
- **[stage_metrics]** task_metrics::pg_007: {"planner_ms": 4081.46, "sql_generator_ms": 4999.21, "executor_repair_ms": 112.26} (Task: pg_007)
- **[KPI]** DEL: 104 (Task: pg_008)
- **[Farm]** Parousia: 1 (Task: pg_008)
- **[Lote]** Lote D: 20 (Task: pg_008)
- **[solved_sql]** task_sql::pg_008: question=Mostre o DEL mais recente do lote D da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  m.value AS metric,
  m.date_record AS data
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'DEL'
  AND l.name = 'Lote D'
ORDER BY l.id, m.date_record DESC; (Task: pg_008)
- **[stage_metrics]** task_metrics::pg_008: {"planner_ms": 3480.48, "sql_generator_ms": 2768.45, "executor_repair_ms": 115.44} (Task: pg_008)
- **[KPI]** Feed Efficiency: 108 (Task: pg_009)
- **[Farm]** Parousia: 1 (Task: pg_009)
- **[solved_sql]** task_sql::pg_009: question=Mostre a media de Feed Efficiency por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_feed_efficiency
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Efficiency'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_009)
- **[stage_metrics]** task_metrics::pg_009: {"planner_ms": 4100.46, "sql_generator_ms": 3066.07, "executor_repair_ms": 110.87} (Task: pg_009)
- **[KPI]** Marmitas: 117 (Task: pg_010)
- **[Farm]** Parousia: 1 (Task: pg_010)
- **[Lote]** Lote C: 19 (Task: pg_010)
- **[solved_sql]** task_sql::pg_010: question=Mostre o total de Marmitas do lote C da fazenda Parousia em janeiro e fevereiro de 2026. || sql=SELECT SUM(m.value) AS total_marmitas
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote C'
  AND k.name_kpi = 'Marmitas'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'; (Task: pg_010)
- **[stage_metrics]** task_metrics::pg_010: {"planner_ms": 4133.3, "sql_generator_ms": 5254.23, "executor_repair_ms": 110.23} (Task: pg_010)
- **[KPI]** preco_leite: 106 (Task: pg_011)
- **[Farm]** Parousia: 1 (Task: pg_011)
- **[solved_sql]** task_sql::pg_011: question=Mostre o preco_leite mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS preco_leite_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'preco_leite'
ORDER BY l.id, m.date_record DESC; (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_011: {"planner_ms": 3647.01, "sql_generator_ms": 4883.8, "executor_repair_ms": 123.07} (Task: pg_011)
- **[KPI]** vaca_mastite: 107 (Task: pg_012)
- **[Farm]** Parousia: 1 (Task: pg_012)
- **[solved_sql]** task_sql::pg_012: question=Utilizando o valor mais recente por lote, mostre o total de vaca_mastite na fazenda Parousia. || sql=SELECT SUM(latest.value) AS total_vacas_mastite_mais_recente
FROM (
  SELECT DISTINCT ON (l.id)
         l.id,
         m.value
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  JOIN public.lote l ON l.id = m.lote_id
  WHERE f.name = 'Parousia'
    AND k.name_kpi = 'vaca_mastite'
  ORDER BY l.id, m.date_record DESC
) latest; (Task: pg_012)
- **[stage_metrics]** task_metrics::pg_012: {"planner_ms": 3765.5, "sql_generator_ms": 5081.04, "executor_repair_ms": 123.42} (Task: pg_012)
- **[KPI]** fat: 104 (Task: pg_013)
- **[KPI]** pro: 105 (Task: pg_013)
- **[Farm]** Parousia: 1 (Task: pg_013)
- **[solved_sql]** task_sql::pg_013: question=Mostre as medias de gordura (fat) e proteina (pro) por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote,
       AVG(CASE WHEN k.name_kpi = 'fat' THEN m.value END) AS media_gordura_fev,
       AVG(CASE WHEN k.name_kpi = 'pro' THEN m.value END) AS media_proteina_fev
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi IN ('fat', 'pro')
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_013: {"planner_ms": 4451.92, "sql_generator_ms": 5345.12, "executor_repair_ms": 116.74} (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_014: {"planner_ms": 3976.93, "sql_generator_ms": 3088.96, "executor_repair_ms": 49.63} (Task: pg_014)
- **[KPI]** Producao: 104 (Task: pg_015)
- **[Farm]** Parousia: 1 (Task: pg_015)
- **[Lote]** Lote A: 17 (Task: pg_015)
- **[Lote]** Lote B: 18 (Task: pg_015)
- **[solved_sql]** task_sql::pg_015: question=Qual a diferenca da producao total entre Lote A e Lote B na fazenda Parousia em fevereiro de 2026 (A menos B)? || sql=WITH lote_totals AS (
    SELECT 
        m.lote_id,
        SUM(m.value) AS total_production
    FROM 
        public.measure m
    JOIN 
        public.farm f ON f.id = m.farm_id
    JOIN 
        public.kpi k ON k.id = m.id_kpi_mea
    JOIN 
        public.lote l ON l.id = m.lote_id
    WHERE 
        f.name = 'Parousia'
        AND k.name_kpi = 'Producao'
        AND l.name IN ('Lote A', 'Lote B')
        AND m.date_record >= DATE '2026-02-01'
        AND m.date_record < DATE '2026-03-01'
    GROUP BY 
        m.lote_id
)
SELECT 
    (SELECT total_production FROM lote_totals WHERE lote_id = 17) - 
    (SELECT total_production FROM lote_totals WHERE lote_id = 18) AS production_difference; (Task: pg_015)
- **[stage_metrics]** task_metrics::pg_015: {"planner_ms": 4597.85, "sql_generator_ms": 5812.87, "executor_repair_llm_ms": 3563.82, "executor_repair_attempts": 2.0, "executor_repair_ms": 7411.24} (Task: pg_015)
- **[KPI]** Producao: 104 (Task: pg_016)
- **[Farm]** Parousia: 1 (Task: pg_016)
- **[solved_sql]** task_sql::pg_016: question=Quantas medicoes de Producao existem por lote na fazenda Parousia? || sql=SELECT l.name AS lote,
       COUNT(*) AS quantidade_medicoes_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
GROUP BY l.name
ORDER BY l.name; (Task: pg_016)
- **[stage_metrics]** task_metrics::pg_016: {"planner_ms": 3312.62, "sql_generator_ms": 2682.76, "executor_repair_ms": 122.01} (Task: pg_016)
- **[stage_metrics]** task_metrics::pg_017: {"planner_ms": 2972.94, "sql_generator_ms": 3906.53, "executor_repair_ms": 54.13} (Task: pg_017)
- **[Farm]** Parousia: 1 (Task: pg_018)
- **[KPI]** Producao: 104 (Task: pg_018)
- **[solved_sql]** task_sql::pg_018: question=Mostre a soma mensal de Producao da fazenda Parousia. || sql=SELECT DATE_TRUNC('month', measure.date_record)::date AS mes,
       SUM(measure.value) AS soma_producao
FROM measure
JOIN kpi ON measure.id_kpi_mea = kpi.id
JOIN farm ON measure.farm_id = farm.id
WHERE kpi.name_kpi = 'Producao'
  AND farm.name = 'Parousia'
GROUP BY mes
ORDER BY mes; (Task: pg_018)
- **[stage_metrics]** task_metrics::pg_018: {"planner_ms": 3680.04, "sql_generator_ms": 2612.16, "executor_repair_ms": 119.45} (Task: pg_018)
- **[KPI]** Producao: 104 (Task: pg_019)
- **[solved_sql]** task_sql::pg_019: question=Pela view mensal, mostre a soma de Producao por lote em fevereiro de 2026. || sql=SELECT l.name AS lote,
       DATE_TRUNC('month', m.date_record)::date AS mes,
       SUM(m.value) AS soma_producao
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE k.name_kpi = 'Producao'
  AND DATE_TRUNC('month', m.date_record)::date = '2026-02-01'
GROUP BY l.name, mes
ORDER BY l.name, mes; (Task: pg_019)
- **[stage_metrics]** task_metrics::pg_019: {"planner_ms": 3780.29, "sql_generator_ms": 2714.0, "executor_repair_ms": 131.4} (Task: pg_019)
- **[KPI]** Producao: 104 (Task: pg_020)
- **[Farm]** Parousia: 1 (Task: pg_020)
- **[solved_sql]** task_sql::pg_020: question=Pela view enriquecida, mostre a media de quality_score de Producao por lote na fazenda Parousia entre janeiro e fevereiro de 2026. || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_quality_score_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_020)
- **[stage_metrics]** task_metrics::pg_020: {"planner_ms": 4231.17, "sql_generator_ms": 4383.79, "executor_repair_ms": 112.06} (Task: pg_020)
- **[Farm]** Parousia: 1 (Task: pg_001)
- **[KPI]** Producao: 104 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Mostre a produção total da fazenda Parousia em 2026. || sql=SELECT SUM(m.value) AS producao_total_2026
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 3743.97, "sql_generator_ms": 2716.94, "executor_repair_ms": 105.04} (Task: pg_001)
- **[KPI]** Producao: 104 (Task: pg_002)
- **[Farm]** Parousia: 1 (Task: pg_002)
- **[solved_sql]** task_sql::pg_002: question=Mostre a produção total da fazenda Parousia em janeiro de 2026. || sql=SELECT SUM(m.value) AS total_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'; (Task: pg_002)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 3713.74, "sql_generator_ms": 4377.54, "executor_repair_llm_ms": 2563.61, "executor_repair_attempts": 2.0, "executor_repair_ms": 169.16} (Task: pg_002)
- **[KPI]** Producao: 104 (Task: pg_003)
- **[Farm]** Parousia: 1 (Task: pg_003)
- **[solved_sql]** task_sql::pg_003: question=Mostre a media de producao por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE k.name_kpi = 'Producao'
  AND f.name = 'Parousia'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_003)
- **[stage_metrics]** task_metrics::pg_003: {"planner_ms": 4137.62, "sql_generator_ms": 2923.42, "executor_repair_ms": 111.92} (Task: pg_003)
- **[Farm]** Parousia: 1 (Task: pg_004)
- **[KPI]** Producao: 104 (Task: pg_004)
- **[solved_sql]** task_sql::pg_004: question=Mostre a producao mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS producao_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
ORDER BY l.id, m.date_record DESC; (Task: pg_004)
- **[stage_metrics]** task_metrics::pg_004: {"planner_ms": 3525.42, "sql_generator_ms": 4489.06, "executor_repair_ms": 100.43} (Task: pg_004)
- **[KPI]** Producao: 104 (Task: pg_005)
- **[Farm]** Parousia: 1 (Task: pg_005)
- **[solved_sql]** task_sql::pg_005: question=Mostre a produção total da fazenda Parousia em fevereiro de 2026. || sql=SELECT SUM(m.value) AS producao_total
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_005)
- **[stage_metrics]** task_metrics::pg_005: {"planner_ms": 3567.81, "sql_generator_ms": 2676.73, "executor_repair_ms": 113.73} (Task: pg_005)
- **[Farm]** Parousia: 1 (Task: pg_006)
- **[KPI]** consumo_medio: 107 (Task: pg_006)
- **[solved_sql]** task_sql::pg_006: question=Qual lote teve a maior media de consumo_medio na fazenda Parousia em fevereiro de 2026? || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_consumo_medio_fev
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'consumo_medio'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY media_consumo_medio_fev DESC
LIMIT 1; (Task: pg_006)
- **[stage_metrics]** task_metrics::pg_006: {"planner_ms": 4057.29, "sql_generator_ms": 5511.76, "executor_repair_ms": 109.59} (Task: pg_006)
- **[KPI]** Feed Cost: 117 (Task: pg_007)
- **[Farm]** Parousia: 1 (Task: pg_007)
- **[solved_sql]** task_sql::pg_007: question=Mostre a media de Feed Cost por lote na fazenda Parousia em janeiro de 2026. || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_feed_cost
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Cost'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_007)
- **[stage_metrics]** task_metrics::pg_007: {"planner_ms": 4081.01, "sql_generator_ms": 3817.78, "executor_repair_ms": 114.05} (Task: pg_007)
- **[Lote]** Lote D: 18 (Task: pg_008)
- **[Farm]** Parousia: 1 (Task: pg_008)
- **[solved_sql]** task_sql::pg_008: question=Mostre o DEL mais recente do lote D da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  m.value AS metric,
  m.date_record AS data
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'DEL'
  AND l.name = 'Lote D'
ORDER BY l.id, m.date_record DESC; (Task: pg_008)
- **[stage_metrics]** task_metrics::pg_008: {"planner_ms": 3507.04, "sql_generator_ms": 4286.75, "executor_repair_ms": 100.45} (Task: pg_008)
- **[KPI]** Feed Efficiency: 118 (Task: pg_009)
- **[Farm]** Parousia: 1 (Task: pg_009)
- **[Lote]** Lote A: 17 (Task: pg_009)
- **[Lote]** Lote B: 18 (Task: pg_009)
- **[Lote]** Lote C: 19 (Task: pg_009)
- **[solved_sql]** task_sql::pg_009: question=Mostre a media de Feed Efficiency por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_feed_efficiency
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Efficiency'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_009)
- **[stage_metrics]** task_metrics::pg_009: {"planner_ms": 4023.24, "sql_generator_ms": 2996.15, "executor_repair_ms": 121.46} (Task: pg_009)
- **[KPI]** Marmitas: 117 (Task: pg_010)
- **[Farm]** Parousia: 1 (Task: pg_010)
- **[Lote]** Lote C: 19 (Task: pg_010)
- **[solved_sql]** task_sql::pg_010: question=Mostre o total de Marmitas do lote C da fazenda Parousia em janeiro e fevereiro de 2026. || sql=SELECT SUM(m.value) AS total_marmitas
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote C'
  AND k.name_kpi = 'Marmitas'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_010)
- **[stage_metrics]** task_metrics::pg_010: {"planner_ms": 4004.49, "sql_generator_ms": 2954.38, "executor_repair_ms": 112.62} (Task: pg_010)
- **[KPI]** preco_leite: 106 (Task: pg_011)
- **[Farm]** Parousia: 1 (Task: pg_011)
- **[solved_sql]** task_sql::pg_011: question=Mostre o preco_leite mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS preco_leite_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'preco_leite'
ORDER BY l.id, m.date_record DESC; (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_011: {"planner_ms": 3528.53, "sql_generator_ms": 4674.75, "executor_repair_ms": 117.23} (Task: pg_011)
- **[KPI]** vaca_mastite: 107 (Task: pg_012)
- **[Farm]** Parousia: 1 (Task: pg_012)
- **[solved_sql]** task_sql::pg_012: question=Utilizando o valor mais recente por lote, mostre o total de vaca_mastite na fazenda Parousia. || sql=SELECT SUM(latest.value) AS total_vacas_mastite_mais_recente
FROM (
  SELECT DISTINCT ON (l.id)
         l.id,
         m.value
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  JOIN public.lote l ON l.id = m.lote_id
  WHERE f.name = 'Parousia'
    AND k.name_kpi = 'vaca_mastite'
  ORDER BY l.id, m.date_record DESC
) latest; (Task: pg_012)
- **[stage_metrics]** task_metrics::pg_012: {"planner_ms": 3600.56, "sql_generator_ms": 4415.44, "executor_repair_ms": 164.49} (Task: pg_012)
- **[KPI]** fat: 104 (Task: pg_013)
- **[KPI]** pro: 105 (Task: pg_013)
- **[Farm]** Parousia: 1 (Task: pg_013)
- **[solved_sql]** task_sql::pg_013: question=Mostre as medias de gordura (fat) e proteina (pro) por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote,
       AVG(CASE WHEN k.name_kpi = 'fat' THEN m.value END) AS media_gordura_fev,
       AVG(CASE WHEN k.name_kpi = 'pro' THEN m.value END) AS media_proteina_fev
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi IN ('fat', 'pro')
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_013: {"planner_ms": 4446.96, "sql_generator_ms": 5330.52, "executor_repair_ms": 120.28} (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_014: {"planner_ms": 3831.3, "sql_generator_ms": 3026.15, "executor_repair_ms": 62.74} (Task: pg_014)
- **[KPI]** Producao: 104 (Task: pg_015)
- **[Farm]** Parousia: 1 (Task: pg_015)
- **[Lote]** Lote A: 17 (Task: pg_015)
- **[Lote]** Lote B: 18 (Task: pg_015)
- **[solved_sql]** task_sql::pg_015: question=Qual a diferenca da producao total entre Lote A e Lote B na fazenda Parousia em fevereiro de 2026 (A menos B)? || sql=WITH prod AS (
  SELECT l.name AS lote,
         SUM(m.value) AS soma_producao
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  JOIN public.lote l ON l.id = m.lote_id
  WHERE f.name = 'Parousia'
    AND k.name_kpi = 'Producao'
    AND l.name IN ('Lote A', 'Lote B')
    AND m.date_record >= DATE '2026-02-01'
    AND m.date_record < DATE '2026-03-01'
  GROUP BY l.name
)
SELECT (SELECT soma_producao FROM prod WHERE lote = 'Lote A') - 
       (SELECT soma_producao FROM prod WHERE lote = 'Lote B') AS diferenca_a_menos_b; (Task: pg_015)
- **[stage_metrics]** task_metrics::pg_015: {"planner_ms": 4574.44, "sql_generator_ms": 5735.45, "executor_repair_llm_ms": 3505.39, "executor_repair_attempts": 2.0, "executor_repair_ms": 7027.58} (Task: pg_015)
- **[KPI]** Producao: 104 (Task: pg_016)
- **[Farm]** Parousia: 1 (Task: pg_016)
- **[solved_sql]** task_sql::pg_016: question=Quantas medicoes de Producao existem por lote na fazenda Parousia? || sql=SELECT l.name AS lote,
       COUNT(*) AS quantidade_medicoes_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
GROUP BY l.name
ORDER BY l.name; (Task: pg_016)
- **[stage_metrics]** task_metrics::pg_016: {"planner_ms": 3575.21, "sql_generator_ms": 2655.45, "executor_repair_ms": 117.38} (Task: pg_016)
- **[KPI]** gordura: 104 (Task: pg_017)
- **[KPI]** proteina: 105 (Task: pg_017)
- **[KPI]** preco_leite: 106 (Task: pg_017)
- **[solved_sql]** task_sql::pg_017: question=Mostre o valor mais recente dos atributos gordura, proteina e preco da tabela dado_complementar. || sql=SELECT DISTINCT ON (dc.atributo)
  dc.atributo,
  dc.value AS valor_mais_recente,
  dc.data_ref AS data_ref
FROM public.dado_complementar dc
WHERE dc.atributo IN ('gordura', 'proteina', 'preco')
ORDER BY dc.atributo, dc.data_ref DESC; (Task: pg_017)
- **[stage_metrics]** task_metrics::pg_017: {"planner_ms": 3056.52, "sql_generator_ms": 2440.55, "executor_repair_ms": 107.53} (Task: pg_017)
- **[Farm]** Parousia: 1 (Task: pg_018)
- **[KPI]** Producao: 104 (Task: pg_018)
- **[solved_sql]** task_sql::pg_018: question=Mostre a soma mensal de Producao da fazenda Parousia. || sql=SELECT DATE_TRUNC('month', measure.date_record)::date AS mes,
       SUM(measure.value) AS soma_producao
FROM measure
JOIN kpi ON measure.id_kpi_mea = kpi.id
JOIN farm ON measure.farm_id = farm.id
WHERE kpi.name_kpi = 'Producao'
  AND farm.name = 'Parousia'
GROUP BY mes
ORDER BY mes; (Task: pg_018)
- **[stage_metrics]** task_metrics::pg_018: {"planner_ms": 3497.14, "sql_generator_ms": 2513.01, "executor_repair_ms": 111.62} (Task: pg_018)
- **[KPI]** Producao: 104 (Task: pg_019)
- **[solved_sql]** task_sql::pg_019: question=Pela view mensal, mostre a soma de Producao por lote em fevereiro de 2026. || sql=SELECT l.name AS lote,
       DATE_TRUNC('month', m.date_record)::date AS mes,
       SUM(m.value) AS soma_producao
FROM measure m
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name, mes
ORDER BY mes; (Task: pg_019)
- **[stage_metrics]** task_metrics::pg_019: {"planner_ms": 3759.26, "sql_generator_ms": 2829.24, "executor_repair_ms": 110.14} (Task: pg_019)
- **[KPI]** Producao: 104 (Task: pg_020)
- **[Farm]** Parousia: 1 (Task: pg_020)
- **[solved_sql]** task_sql::pg_020: question=Pela view enriquecida, mostre a media de quality_score de Producao por lote na fazenda Parousia entre janeiro e fevereiro de 2026. || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_quality_score_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_020)
- **[stage_metrics]** task_metrics::pg_020: {"planner_ms": 3998.47, "sql_generator_ms": 4339.15, "executor_repair_ms": 118.74} (Task: pg_020)
- **[Farm]** Parousia: 1 (Task: pg_001)
- **[KPI]** Producao: 104 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Mostre a produção total da fazenda Parousia em 2026. || sql=SELECT SUM(m.value) AS producao_total
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 3513.13, "sql_generator_ms": 4092.97, "executor_repair_ms": 122.72} (Task: pg_001)
- **[KPI]** Producao: 104 (Task: pg_002)
- **[Farm]** Parousia: 1 (Task: pg_002)
- **[solved_sql]** task_sql::pg_002: question=Mostre a produção total da fazenda Parousia em janeiro de 2026. || sql=SELECT SUM(m.value) AS total_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'; (Task: pg_002)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 3487.41, "sql_generator_ms": 4229.97, "executor_repair_ms": 103.91} (Task: pg_002)
- **[Farm]** Parousia: 1 (Task: pg_003)
- **[KPI]** Producao: 104 (Task: pg_003)
- **[solved_sql]** task_sql::pg_003: question=Mostre a media de producao por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote, AVG(m.value) AS media_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_003)
- **[stage_metrics]** task_metrics::pg_003: {"planner_ms": 4269.75, "sql_generator_ms": 4790.74, "executor_repair_ms": 117.29} (Task: pg_003)
- **[KPI]** Producao: 104 (Task: pg_004)
- **[Farm]** Parousia: 1 (Task: pg_004)
- **[solved_sql]** task_sql::pg_004: question=Mostre a producao mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS producao_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
ORDER BY l.id, m.date_record DESC; (Task: pg_004)
- **[stage_metrics]** task_metrics::pg_004: {"planner_ms": 3507.13, "sql_generator_ms": 2748.22, "executor_repair_ms": 104.52} (Task: pg_004)
- **[Farm]** Parousia: 1 (Task: pg_005)
- **[KPI]** Producao: 104 (Task: pg_005)
- **[solved_sql]** task_sql::pg_005: question=Mostre a produção total da fazenda Parousia em fevereiro de 2026. || sql=SELECT SUM(m.value) AS total_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_005)
- **[stage_metrics]** task_metrics::pg_005: {"planner_ms": 3531.99, "sql_generator_ms": 4377.65, "executor_repair_llm_ms": 2563.72, "executor_repair_attempts": 2.0, "executor_repair_ms": 168.89} (Task: pg_005)
- **[Farm]** Parousia: 1 (Task: pg_006)
- **[KPI]** consumo_medio: 106 (Task: pg_006)
- **[solved_sql]** task_sql::pg_006: question=Qual lote teve a maior media de consumo_medio na fazenda Parousia em fevereiro de 2026? || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_consumo_medio_fev
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'consumo_medio'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY media_consumo_medio_fev DESC
LIMIT 1; (Task: pg_006)
- **[stage_metrics]** task_metrics::pg_006: {"planner_ms": 3767.77, "sql_generator_ms": 5466.72, "executor_repair_ms": 117.87} (Task: pg_006)
- **[KPI]** Feed Cost: 118 (Task: pg_007)
- **[Farm]** Parousia: 1 (Task: pg_007)
- **[solved_sql]** task_sql::pg_007: question=Mostre a media de Feed Cost por lote na fazenda Parousia em janeiro de 2026. || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_feed_cost
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Cost'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_007)
- **[stage_metrics]** task_metrics::pg_007: {"planner_ms": 3987.05, "sql_generator_ms": 2932.07, "executor_repair_ms": 110.63} (Task: pg_007)
- **[KPI]** DEL: 104 (Task: pg_008)
- **[Farm]** Parousia: 1 (Task: pg_008)
- **[Lote]** Lote D: 20 (Task: pg_008)
- **[solved_sql]** task_sql::pg_008: question=Mostre o DEL mais recente do lote D da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  m.value AS metric,
  m.date_record AS data
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'DEL'
  AND l.name = 'Lote D'
ORDER BY l.id, m.date_record DESC; (Task: pg_008)
- **[stage_metrics]** task_metrics::pg_008: {"planner_ms": 3374.78, "sql_generator_ms": 2722.54, "executor_repair_ms": 110.59} (Task: pg_008)
- **[KPI]** Feed Efficiency: 108 (Task: pg_009)
- **[Farm]** Parousia: 1 (Task: pg_009)
- **[solved_sql]** task_sql::pg_009: question=Mostre a media de Feed Efficiency por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_feed_efficiency
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Efficiency'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_009)
- **[stage_metrics]** task_metrics::pg_009: {"planner_ms": 3993.4, "sql_generator_ms": 4594.21, "executor_repair_ms": 94.31} (Task: pg_009)
- **[KPI]** Marmitas: 117 (Task: pg_010)
- **[Farm]** Parousia: 1 (Task: pg_010)
- **[Lote]** Lote C: 19 (Task: pg_010)
- **[solved_sql]** task_sql::pg_010: question=Mostre o total de Marmitas do lote C da fazenda Parousia em janeiro e fevereiro de 2026. || sql=SELECT SUM(m.value) AS total_marmitas
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote C'
  AND k.name_kpi = 'Marmitas'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_010)
- **[stage_metrics]** task_metrics::pg_010: {"planner_ms": 3956.39, "sql_generator_ms": 2889.87, "executor_repair_ms": 119.65} (Task: pg_010)
- **[KPI]** preco_leite: 106 (Task: pg_011)
- **[Farm]** Parousia: 1 (Task: pg_011)
- **[solved_sql]** task_sql::pg_011: question=Mostre o preco_leite mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS preco_leite_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'preco_leite'
ORDER BY l.id, m.date_record DESC; (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_011: {"planner_ms": 3516.41, "sql_generator_ms": 4633.03, "executor_repair_ms": 114.73} (Task: pg_011)
- **[KPI]** vaca_mastite: 107 (Task: pg_012)
- **[Farm]** Parousia: 1 (Task: pg_012)
- **[solved_sql]** task_sql::pg_012: question=Utilizando o valor mais recente por lote, mostre o total de vaca_mastite na fazenda Parousia. || sql=SELECT SUM(latest.value) AS total_vacas_mastite_mais_recente
FROM (
  SELECT DISTINCT ON (l.id)
         l.id,
         m.value
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  JOIN public.lote l ON l.id = m.lote_id
  WHERE f.name = 'Parousia'
    AND k.name_kpi = 'vaca_mastite'
  ORDER BY l.id, m.date_record DESC
) latest; (Task: pg_012)
- **[stage_metrics]** task_metrics::pg_012: {"planner_ms": 3573.45, "sql_generator_ms": 4912.29, "executor_repair_ms": 126.22} (Task: pg_012)
- **[KPI]** fat: 104 (Task: pg_013)
- **[KPI]** pro: 105 (Task: pg_013)
- **[Farm]** Parousia: 1 (Task: pg_013)
- **[solved_sql]** task_sql::pg_013: question=Mostre as medias de gordura (fat) e proteina (pro) por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote,
       AVG(CASE WHEN k.name_kpi = 'fat' THEN m.value END) AS media_gordura_fev,
       AVG(CASE WHEN k.name_kpi = 'pro' THEN m.value END) AS media_proteina_fev
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi IN ('fat', 'pro')
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_013: {"planner_ms": 4719.24, "sql_generator_ms": 3293.85, "executor_repair_ms": 122.1} (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_014: {"planner_ms": 4227.82, "sql_generator_ms": 3021.91, "executor_repair_llm_ms": 2690.59, "executor_repair_attempts": 2.0, "executor_repair_ms": 5580.27} (Task: pg_014)
- **[Lote]** Lote A: 17 (Task: pg_015)
- **[Lote]** Lote B: 18 (Task: pg_015)
- **[solved_sql]** task_sql::pg_015: question=Qual a diferenca da producao total entre Lote A e Lote B na fazenda Parousia em fevereiro de 2026 (A menos B)? || sql=WITH prod AS (
  SELECT l.name AS lote,
         SUM(m.value) AS soma_producao
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  JOIN public.lote l ON l.id = m.lote_id
  WHERE f.name = 'Parousia'
    AND k.name_kpi = 'Producao'
    AND l.name IN ('Lote A', 'Lote B')
    AND m.date_record >= DATE '2026-02-01'
    AND m.date_record < DATE '2026-03-01'
  GROUP BY l.name
)
SELECT MAX(CASE WHEN lote = 'Lote A' THEN soma_producao END)
       - MAX(CASE WHEN lote = 'Lote B' THEN soma_producao END) AS diferenca_a_menos_b
FROM prod; (Task: pg_015)
- **[stage_metrics]** task_metrics::pg_015: {"planner_ms": 4357.7, "sql_generator_ms": 3548.88, "executor_repair_ms": 120.68} (Task: pg_015)
- **[KPI]** Producao: 104 (Task: pg_016)
- **[Farm]** Parousia: 1 (Task: pg_016)
- **[solved_sql]** task_sql::pg_016: question=Quantas medicoes de Producao existem por lote na fazenda Parousia? || sql=SELECT l.name AS lote,
       COUNT(m.id) AS quantidade_medicoes
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
GROUP BY l.name
ORDER BY l.name; (Task: pg_016)
- **[stage_metrics]** task_metrics::pg_016: {"planner_ms": 3739.77, "sql_generator_ms": 2588.03, "executor_repair_ms": 120.46} (Task: pg_016)
- **[KPI]** gordura: preco (Task: pg_017)
- **[KPI]** proteina: preco (Task: pg_017)
- **[KPI]** preco: preco (Task: pg_017)
- **[solved_sql]** task_sql::pg_017: question=Mostre o valor mais recente dos atributos gordura, proteina e preco da tabela dado_complementar. || sql=SELECT DISTINCT ON (dc.atributo)
  dc.atributo,
  dc.value AS valor_mais_recente,
  dc.data_ref AS data_ref
FROM public.dado_complementar dc
WHERE dc.atributo IN ('gordura', 'proteina', 'preco')
ORDER BY dc.atributo, dc.data_ref DESC; (Task: pg_017)
- **[stage_metrics]** task_metrics::pg_017: {"planner_ms": 3065.45, "sql_generator_ms": 2452.2, "executor_repair_ms": 106.55} (Task: pg_017)
- **[Farm]** Parousia: 1 (Task: pg_018)
- **[KPI]** Producao: 104 (Task: pg_018)
- **[solved_sql]** task_sql::pg_018: question=Mostre a soma mensal de Producao da fazenda Parousia. || sql=SELECT DATE_TRUNC('month', measure.date_record)::date AS mes,
       SUM(measure.value) AS soma_producao
FROM measure
JOIN kpi ON measure.id_kpi_mea = kpi.id
JOIN farm ON measure.farm_id = farm.id
WHERE kpi.name_kpi = 'Producao'
  AND farm.name = 'Parousia'
GROUP BY mes
ORDER BY mes; (Task: pg_018)
- **[stage_metrics]** task_metrics::pg_018: {"planner_ms": 3515.88, "sql_generator_ms": 2525.0, "executor_repair_ms": 95.96} (Task: pg_018)
- **[KPI]** Producao: 104 (Task: pg_019)
- **[Lote]** Lote A: 17 (Task: pg_019)
- **[Lote]** Lote B: 18 (Task: pg_019)
- **[Lote]** Lote C: 19 (Task: pg_019)
- **[solved_sql]** task_sql::pg_019: question=Pela view mensal, mostre a soma de Producao por lote em fevereiro de 2026. || sql=SELECT l.name AS lote,
       DATE_TRUNC('month', m.date_record)::date AS mes,
       SUM(m.value) AS soma_producao
FROM measure m
JOIN kpi k ON m.id_kpi_mea = k.id
JOIN lote l ON m.lote_id = l.id
WHERE k.name_kpi = 'Producao'
  AND DATE_TRUNC('month', m.date_record)::date = '2026-02-01'
GROUP BY l.name, mes
ORDER BY l.name, mes; (Task: pg_019)
- **[stage_metrics]** task_metrics::pg_019: {"planner_ms": 3596.14, "sql_generator_ms": 4029.29, "executor_repair_ms": 121.55} (Task: pg_019)
- **[KPI]** Producao: 104 (Task: pg_020)
- **[Farm]** Parousia: 1 (Task: pg_020)
- **[solved_sql]** task_sql::pg_020: question=Pela view enriquecida, mostre a media de quality_score de Producao por lote na fazenda Parousia entre janeiro e fevereiro de 2026. || sql=SELECT l.name AS lote,
       AVG(CASE WHEN k.name_kpi = 'Producao' THEN m.value END) AS media_quality_score_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_020)
- **[stage_metrics]** task_metrics::pg_020: {"planner_ms": 4016.75, "sql_generator_ms": 4797.96, "executor_repair_ms": 114.66} (Task: pg_020)
- **[Farm]** Parousia: 1 (Task: pg_001)
- **[KPI]** Producao: 104 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Mostre a produção total da fazenda Parousia em 2026. || sql=SELECT SUM(m.value) AS producao_total_2026
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 3636.85, "sql_generator_ms": 2677.34, "executor_repair_ms": 106.2} (Task: pg_001)
- **[KPI]** Producao: 104 (Task: pg_002)
- **[Farm]** Parousia: 1 (Task: pg_002)
- **[solved_sql]** task_sql::pg_002: question=Mostre a produção total da fazenda Parousia em janeiro de 2026. || sql=SELECT SUM(m.value) AS total_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'; (Task: pg_002)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 3498.86, "sql_generator_ms": 6345.4, "executor_repair_llm_ms": 2588.39, "executor_repair_attempts": 2.0, "executor_repair_ms": 174.11} (Task: pg_002)
- **[Farm]** Parousia: 1 (Task: pg_003)
- **[KPI]** Producao: 104 (Task: pg_003)
- **[solved_sql]** task_sql::pg_003: question=Mostre a media de producao por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote, AVG(m.value) AS media_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'Producao'
  AND f.name = 'Parousia'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_003)
- **[stage_metrics]** task_metrics::pg_003: {"planner_ms": 3920.52, "sql_generator_ms": 4752.23, "executor_repair_ms": 119.91} (Task: pg_003)
- **[KPI]** Producao: 104 (Task: pg_004)
- **[Farm]** Parousia: 1 (Task: pg_004)
- **[solved_sql]** task_sql::pg_004: question=Mostre a producao mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS producao_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
ORDER BY l.id, m.date_record DESC; (Task: pg_004)
- **[stage_metrics]** task_metrics::pg_004: {"planner_ms": 3438.66, "sql_generator_ms": 4558.82, "executor_repair_ms": 107.78} (Task: pg_004)
- **[Farm]** Parousia: 1 (Task: pg_005)
- **[KPI]** Producao: 104 (Task: pg_005)
- **[solved_sql]** task_sql::pg_005: question=Mostre a produção total da fazenda Parousia em fevereiro de 2026. || sql=SELECT SUM(m.value) AS producao_total
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_005)
- **[stage_metrics]** task_metrics::pg_005: {"planner_ms": 3427.51, "sql_generator_ms": 2656.15, "executor_repair_ms": 106.09} (Task: pg_005)
- **[Farm]** Parousia: 1 (Task: pg_006)
- **[KPI]** consumo_medio: 107 (Task: pg_006)
- **[solved_sql]** task_sql::pg_006: question=Qual lote teve a maior media de consumo_medio na fazenda Parousia em fevereiro de 2026? || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_consumo_medio_fev
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'consumo_medio'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY media_consumo_medio_fev DESC
LIMIT 1; (Task: pg_006)
- **[stage_metrics]** task_metrics::pg_006: {"planner_ms": 3792.63, "sql_generator_ms": 5484.39, "executor_repair_ms": 108.81} (Task: pg_006)
- **[KPI]** Feed Cost: 118 (Task: pg_007)
- **[Farm]** Parousia: 1 (Task: pg_007)
- **[solved_sql]** task_sql::pg_007: question=Mostre a media de Feed Cost por lote na fazenda Parousia em janeiro de 2026. || sql=SELECT l.name AS lote_name, AVG(m.value) AS avg_feed_cost
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Cost'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_007)
- **[stage_metrics]** task_metrics::pg_007: {"planner_ms": 3765.78, "sql_generator_ms": 4681.37, "executor_repair_ms": 111.8} (Task: pg_007)
- **[Lote ID]** Lote D: 18 (Task: pg_008)
- **[Farm ID]** Parousia: 1 (Task: pg_008)
- **[solved_sql]** task_sql::pg_008: question=Mostre o DEL mais recente do lote D da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  m.value AS metric,
  m.date_record AS data
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'DEL'
  AND l.name = 'Lote D'
ORDER BY l.id, m.date_record DESC; (Task: pg_008)
- **[stage_metrics]** task_metrics::pg_008: {"planner_ms": 3493.91, "sql_generator_ms": 2694.04, "executor_repair_ms": 111.68} (Task: pg_008)
- **[KPI]** Feed Efficiency: 119 (Task: pg_009)
- **[Farm ID]** Parousia: 1 (Task: pg_009)
- **[solved_sql]** task_sql::pg_009: question=Mostre a media de Feed Efficiency por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_feed_efficiency
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Efficiency'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_009)
- **[stage_metrics]** task_metrics::pg_009: {"planner_ms": 3972.55, "sql_generator_ms": 2847.98, "executor_repair_ms": 120.4} (Task: pg_009)
- **[Farm ID]** Parousia: 1 (Task: pg_010)
- **[Lote ID]** Lote C: 19 (Task: pg_010)
- **[solved_sql]** task_sql::pg_010: question=Mostre o total de Marmitas do lote C da fazenda Parousia em janeiro e fevereiro de 2026. || sql=SELECT SUM(m.value) AS total_marmitas
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote C'
  AND k.name_kpi = 'Marmitas'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'; (Task: pg_010)
- **[stage_metrics]** task_metrics::pg_010: {"planner_ms": 3956.0, "sql_generator_ms": 2900.32, "executor_repair_ms": 123.31} (Task: pg_010)
- **[KPI ID]** preco_leite: 106 (Task: pg_011)
- **[Farm ID]** Parousia: 1 (Task: pg_011)
- **[solved_sql]** task_sql::pg_011: question=Mostre o preco_leite mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS preco_leite_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'preco_leite'
ORDER BY l.id, m.date_record DESC; (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_011: {"planner_ms": 3487.56, "sql_generator_ms": 4523.63, "executor_repair_ms": 126.25} (Task: pg_011)
- **[KPI ID]** vaca_mastite: 107 (Task: pg_012)
- **[Farm ID]** Parousia: 1 (Task: pg_012)
- **[solved_sql]** task_sql::pg_012: question=Utilizando o valor mais recente por lote, mostre o total de vaca_mastite na fazenda Parousia. || sql=SELECT SUM(latest.value) AS total_vacas_mastite_mais_recente
FROM (
  SELECT DISTINCT ON (l.id)
         l.id,
         m.value
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  JOIN public.lote l ON l.id = m.lote_id
  WHERE f.name = 'Parousia'
    AND k.name_kpi = 'vaca_mastite'
  ORDER BY l.id, m.date_record DESC
) latest; (Task: pg_012)
- **[stage_metrics]** task_metrics::pg_012: {"planner_ms": 3636.02, "sql_generator_ms": 4337.16, "executor_repair_ms": 153.88} (Task: pg_012)
- **[KPI ID]** fat: 104 (Task: pg_013)
- **[KPI ID]** pro: 105 (Task: pg_013)
- **[Farm ID]** Parousia: 1 (Task: pg_013)
- **[solved_sql]** task_sql::pg_013: question=Mostre as medias de gordura (fat) e proteina (pro) por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote,
       AVG(CASE WHEN k.name_kpi = 'fat' THEN m.value END) AS media_gordura_fev,
       AVG(CASE WHEN k.name_kpi = 'pro' THEN m.value END) AS media_proteina_fev
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi IN ('fat', 'pro')
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_013: {"planner_ms": 4428.69, "sql_generator_ms": 5272.33, "executor_repair_ms": 117.91} (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_014: {"planner_ms": 3827.1, "sql_generator_ms": 2983.4, "executor_repair_ms": 64.39} (Task: pg_014)
- **[KPI ID]** Producao: 104 (Task: pg_015)
- **[Farm ID]** Parousia: 1 (Task: pg_015)
- **[Lote ID]** Lote A: 17 (Task: pg_015)
- **[Lote ID]** Lote B: 18 (Task: pg_015)
- **[solved_sql]** task_sql::pg_015: question=Qual a diferenca da producao total entre Lote A e Lote B na fazenda Parousia em fevereiro de 2026 (A menos B)? || sql=WITH lote_totals AS (
    SELECT 
        m.lote_id,
        SUM(m.value) AS total_production
    FROM 
        public.measure m
    JOIN 
        public.farm f ON f.id = m.farm_id
    JOIN 
        public.kpi k ON k.id = m.id_kpi_mea
    JOIN 
        public.lote l ON l.id = m.lote_id
    WHERE 
        f.name = 'Parousia'
        AND k.name_kpi = 'Producao'
        AND l.name IN ('Lote A', 'Lote B')
        AND m.date_record >= DATE '2026-02-01'
        AND m.date_record < DATE '2026-03-01'
    GROUP BY 
        m.lote_id
)
SELECT 
    (SELECT total_production FROM lote_totals WHERE lote_id = 17) - 
    (SELECT total_production FROM lote_totals WHERE lote_id = 18) AS production_difference; (Task: pg_015)
- **[stage_metrics]** task_metrics::pg_015: {"planner_ms": 4215.31, "sql_generator_ms": 7439.89, "executor_repair_llm_ms": 3447.79, "executor_repair_attempts": 2.0, "executor_repair_ms": 7248.88} (Task: pg_015)
- **[KPI ID]** Producao: 104 (Task: pg_016)
- **[Farm ID]** Parousia: 1 (Task: pg_016)
- **[solved_sql]** task_sql::pg_016: question=Quantas medicoes de Producao existem por lote na fazenda Parousia? || sql=SELECT l.name AS lote,
       COUNT(*) AS quantidade_medicoes_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
GROUP BY l.name
ORDER BY l.name; (Task: pg_016)
- **[stage_metrics]** task_metrics::pg_016: {"planner_ms": 3578.17, "sql_generator_ms": 2618.47, "executor_repair_ms": 102.17} (Task: pg_016)
- **[KPI ID]** gordura: preco (Task: pg_017)
- **[KPI ID]** proteina: preco (Task: pg_017)
- **[KPI ID]** preco: preco (Task: pg_017)
- **[solved_sql]** task_sql::pg_017: question=Mostre o valor mais recente dos atributos gordura, proteina e preco da tabela dado_complementar. || sql=SELECT DISTINCT ON (dc.atributo)
  dc.atributo,
  dc.value AS valor_mais_recente,
  dc.data_ref AS data_ref
FROM public.dado_complementar dc
WHERE dc.atributo IN ('gordura', 'proteina', 'preco')
ORDER BY dc.atributo, dc.data_ref DESC; (Task: pg_017)
- **[stage_metrics]** task_metrics::pg_017: {"planner_ms": 3061.35, "sql_generator_ms": 2455.05, "executor_repair_ms": 105.11} (Task: pg_017)
- **[Farm ID]** Parousia: 1 (Task: pg_018)
- **[KPI ID]** Producao: 104 (Task: pg_018)
- **[solved_sql]** task_sql::pg_018: question=Mostre a soma mensal de Producao da fazenda Parousia. || sql=SELECT DATE_TRUNC('month', measure.date_record)::date AS mes,
       SUM(measure.value) AS soma_producao
FROM measure
JOIN kpi ON measure.id_kpi_mea = kpi.id
JOIN farm ON measure.farm_id = farm.id
WHERE kpi.name_kpi = 'Producao'
  AND farm.name = 'Parousia'
GROUP BY mes
ORDER BY mes; (Task: pg_018)
- **[stage_metrics]** task_metrics::pg_018: {"planner_ms": 3519.91, "sql_generator_ms": 2521.34, "executor_repair_ms": 119.73} (Task: pg_018)
- **[KPI ID]** Producao: 104 (Task: pg_019)
- **[Lote ID]** Lote A: 17 (Task: pg_019)
- **[Lote ID]** Lote B: 18 (Task: pg_019)
- **[solved_sql]** task_sql::pg_019: question=Pela view mensal, mostre a soma de Producao por lote em fevereiro de 2026. || sql=SELECT l.name AS lote,
       DATE_TRUNC('month', m.date_record)::date AS mes,
       SUM(m.value) AS soma_producao
FROM measure m
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'Producao'
  AND DATE_TRUNC('month', m.date_record)::date = '2026-02-01'
GROUP BY l.name, mes
ORDER BY l.name, mes; (Task: pg_019)
- **[stage_metrics]** task_metrics::pg_019: {"planner_ms": 3594.22, "sql_generator_ms": 4542.58, "executor_repair_ms": 97.96} (Task: pg_019)
- **[KPI ID]** Producao: 104 (Task: pg_020)
- **[Farm ID]** Parousia: 1 (Task: pg_020)
- **[solved_sql]** task_sql::pg_020: question=Pela view enriquecida, mostre a media de quality_score de Producao por lote na fazenda Parousia entre janeiro e fevereiro de 2026. || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_quality_score_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_020)
- **[stage_metrics]** task_metrics::pg_020: {"planner_ms": 4040.53, "sql_generator_ms": 4747.88, "executor_repair_ms": 118.52} (Task: pg_020)
- **[Farm ID]** Parousia: 1 (Task: pg_001)
- **[KPI ID]** Producao: 104 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Mostre a produção total da fazenda Parousia em 2026. || sql=SELECT SUM(m.value) AS producao_total_2026
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 3657.92, "sql_generator_ms": 4184.06, "executor_repair_ms": 109.95} (Task: pg_001)
- **[KPI ID]** Producao: 104 (Task: pg_002)
- **[Farm ID]** Parousia: 1 (Task: pg_002)
- **[solved_sql]** task_sql::pg_002: question=Mostre a produção total da fazenda Parousia em janeiro de 2026. || sql=SELECT SUM(m.value) AS total_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'; (Task: pg_002)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 3577.97, "sql_generator_ms": 2673.17, "executor_repair_ms": 91.79} (Task: pg_002)
- **[Farm ID]** Parousia: 1 (Task: pg_003)
- **[KPI ID]** Producao: 104 (Task: pg_003)
- **[solved_sql]** task_sql::pg_003: question=Mostre a media de producao por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote, AVG(m.value) AS media_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_003)
- **[stage_metrics]** task_metrics::pg_003: {"planner_ms": 4087.06, "sql_generator_ms": 4838.62, "executor_repair_ms": 108.66} (Task: pg_003)
- **[KPI ID]** Producao: 104 (Task: pg_004)
- **[Farm ID]** Parousia: 1 (Task: pg_004)
- **[solved_sql]** task_sql::pg_004: question=Mostre a producao mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS producao_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
ORDER BY l.id, m.date_record DESC; (Task: pg_004)
- **[stage_metrics]** task_metrics::pg_004: {"planner_ms": 3486.85, "sql_generator_ms": 4596.12, "executor_repair_ms": 117.52} (Task: pg_004)
- **[Farm ID]** Parousia: 1 (Task: pg_005)
- **[KPI ID]** Producao: 104 (Task: pg_005)
- **[solved_sql]** task_sql::pg_005: question=Mostre a produção total da fazenda Parousia em fevereiro de 2026. || sql=SELECT SUM(m.value) AS producao_total
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_005)
- **[stage_metrics]** task_metrics::pg_005: {"planner_ms": 3425.33, "sql_generator_ms": 2644.54, "executor_repair_ms": 111.79} (Task: pg_005)
- **[Farm ID]** Parousia: 1 (Task: pg_006)
- **[KPI ID]** consumo_medio: 107 (Task: pg_006)
- **[solved_sql]** task_sql::pg_006: question=Qual lote teve a maior media de consumo_medio na fazenda Parousia em fevereiro de 2026? || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_consumo_medio_fev
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'consumo_medio'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY media_consumo_medio_fev DESC
LIMIT 1; (Task: pg_006)
- **[stage_metrics]** task_metrics::pg_006: {"planner_ms": 4059.88, "sql_generator_ms": 5502.14, "executor_repair_ms": 114.07} (Task: pg_006)
- **[KPI ID]** Feed Cost: 117 (Task: pg_007)
- **[Farm ID]** Parousia: 1 (Task: pg_007)
- **[solved_sql]** task_sql::pg_007: question=Mostre a media de Feed Cost por lote na fazenda Parousia em janeiro de 2026. || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_feed_cost
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Cost'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_007)
- **[stage_metrics]** task_metrics::pg_007: {"planner_ms": 4037.19, "sql_generator_ms": 2968.18, "executor_repair_ms": 108.2} (Task: pg_007)
- **[KPI ID]** DEL: 104 (Task: pg_008)
- **[Farm ID]** Parousia: 1 (Task: pg_008)
- **[Lote ID]** Lote D: 20 (Task: pg_008)
- **[solved_sql]** task_sql::pg_008: question=Mostre o DEL mais recente do lote D da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  m.value AS metric,
  m.date_record AS data
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'DEL'
  AND l.name = 'Lote D'
ORDER BY l.id, m.date_record DESC; (Task: pg_008)
- **[stage_metrics]** task_metrics::pg_008: {"planner_ms": 3502.79, "sql_generator_ms": 2707.42, "executor_repair_ms": 113.62} (Task: pg_008)
- **[KPI ID]** Feed Efficiency: 117 (Task: pg_009)
- **[Farm ID]** Parousia: 1 (Task: pg_009)
- **[solved_sql]** task_sql::pg_009: question=Mostre a media de Feed Efficiency por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote, AVG(m.value) AS media_feed_efficiency
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Efficiency'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_009)
- **[stage_metrics]** task_metrics::pg_009: {"planner_ms": 4002.07, "sql_generator_ms": 4637.71, "executor_repair_ms": 103.58} (Task: pg_009)
- **[KPI ID]** Marmitas: 117 (Task: pg_010)
- **[Farm ID]** Parousia: 1 (Task: pg_010)
- **[Lote ID]** Lote C: 19 (Task: pg_010)
- **[solved_sql]** task_sql::pg_010: question=Mostre o total de Marmitas do lote C da fazenda Parousia em janeiro e fevereiro de 2026. || sql=SELECT SUM(m.value) AS total_marmitas
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote C'
  AND k.name_kpi = 'Marmitas'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'; (Task: pg_010)
- **[stage_metrics]** task_metrics::pg_010: {"planner_ms": 3975.95, "sql_generator_ms": 2918.16, "executor_repair_ms": 104.6} (Task: pg_010)
- **[KPI ID]** preco_leite: 106 (Task: pg_011)
- **[Farm ID]** Parousia: 1 (Task: pg_011)
- **[solved_sql]** task_sql::pg_011: question=Mostre o preco_leite mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS preco_leite_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'preco_leite'
ORDER BY l.id, m.date_record DESC; (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_011: {"planner_ms": 3455.97, "sql_generator_ms": 4670.04, "executor_repair_ms": 126.32} (Task: pg_011)
- **[KPI ID]** vaca_mastite: 107 (Task: pg_012)
- **[Farm ID]** Parousia: 1 (Task: pg_012)
- **[solved_sql]** task_sql::pg_012: question=Utilizando o valor mais recente por lote, mostre o total de vaca_mastite na fazenda Parousia. || sql=SELECT SUM(latest.value) AS total_vacas_mastite_mais_recente
FROM (
  SELECT DISTINCT ON (l.id)
         l.id,
         m.value
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  JOIN public.lote l ON l.id = m.lote_id
  WHERE f.name = 'Parousia'
    AND k.name_kpi = 'vaca_mastite'
  ORDER BY l.id, m.date_record DESC
) latest; (Task: pg_012)
- **[stage_metrics]** task_metrics::pg_012: {"planner_ms": 3657.64, "sql_generator_ms": 4373.07, "executor_repair_ms": 174.37} (Task: pg_012)
- **[KPI ID]** fat: 104 (Task: pg_013)
- **[KPI ID]** pro: 105 (Task: pg_013)
- **[Farm ID]** Parousia: 1 (Task: pg_013)
- **[solved_sql]** task_sql::pg_013: question=Mostre as medias de gordura (fat) e proteina (pro) por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote,
       AVG(CASE WHEN k.name_kpi = 'fat' THEN m.value END) AS media_gordura_fev,
       AVG(CASE WHEN k.name_kpi = 'pro' THEN m.value END) AS media_proteina_fev
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi IN ('fat', 'pro')
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_013: {"planner_ms": 4415.86, "sql_generator_ms": 5287.13, "executor_repair_ms": 117.6} (Task: pg_013)
- **[KPI ID]** Total Feed Cost: 104 (Task: pg_014)
- **[Farm ID]** Parousia: 1 (Task: pg_014)
- **[solved_sql]** task_sql::pg_014: question=Liste os 3 maiores valores de Total Feed Cost da fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote,
       m.date_record AS data,
       m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Total Feed Cost'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
ORDER BY m.value DESC, m.date_record DESC
FETCH FIRST 3 ROWS ONLY; (Task: pg_014)
- **[stage_metrics]** task_metrics::pg_014: {"planner_ms": 4277.41, "sql_generator_ms": 5293.16, "executor_repair_ms": 111.02} (Task: pg_014)
- **[KPI ID]** Producao: 104 (Task: pg_015)
- **[Farm ID]** Parousia: 1 (Task: pg_015)
- **[Lote ID]** Lote A: 17 (Task: pg_015)
- **[Lote ID]** Lote B: 18 (Task: pg_015)
- **[solved_sql]** task_sql::pg_015: question=Qual a diferenca da producao total entre Lote A e Lote B na fazenda Parousia em fevereiro de 2026 (A menos B)? || sql=WITH prod AS (
  SELECT l.name AS lote,
         SUM(m.value) AS soma_producao
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  JOIN public.lote l ON l.id = m.lote_id
  WHERE f.name = 'Parousia'
    AND k.name_kpi = 'Producao'
    AND l.name IN ('Lote A', 'Lote B')
    AND m.date_record >= DATE '2026-02-01'
    AND m.date_record < DATE '2026-03-01'
  GROUP BY l.name
)
SELECT MAX(CASE WHEN lote = 'Lote A' THEN soma_producao END)
       - MAX(CASE WHEN lote = 'Lote B' THEN soma_producao END) AS diferenca_a_menos_b
FROM prod; (Task: pg_015)
- **[stage_metrics]** task_metrics::pg_015: {"planner_ms": 4332.59, "sql_generator_ms": 6253.95, "executor_repair_ms": 113.02} (Task: pg_015)
- **[KPI ID]** Producao: 104 (Task: pg_016)
- **[Farm ID]** Parousia: 1 (Task: pg_016)
- **[solved_sql]** task_sql::pg_016: question=Quantas medicoes de Producao existem por lote na fazenda Parousia? || sql=SELECT l.name AS lote,
       COUNT(*) AS quantidade_medicoes_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
GROUP BY l.name
ORDER BY l.name; (Task: pg_016)
- **[stage_metrics]** task_metrics::pg_016: {"planner_ms": 3560.1, "sql_generator_ms": 2618.64, "executor_repair_ms": 113.89} (Task: pg_016)
- **[attribute_mapping]** gordura: preco (Task: pg_017)
- **[attribute_mapping]** proteina: preco (Task: pg_017)
- **[attribute_mapping]** preco: preco (Task: pg_017)
- **[solved_sql]** task_sql::pg_017: question=Mostre o valor mais recente dos atributos gordura, proteina e preco da tabela dado_complementar. || sql=SELECT DISTINCT ON (dc.atributo)
  dc.atributo,
  dc.value AS valor_mais_recente,
  dc.data_ref AS data_ref
FROM public.dado_complementar dc
WHERE dc.atributo IN ('gordura', 'proteina', 'preco')
ORDER BY dc.atributo, dc.data_ref DESC; (Task: pg_017)
- **[stage_metrics]** task_metrics::pg_017: {"planner_ms": 3044.35, "sql_generator_ms": 2454.21, "executor_repair_ms": 115.93} (Task: pg_017)
- **[Farm ID]** Parousia: 1 (Task: pg_018)
- **[KPI ID]** Producao: 104 (Task: pg_018)
- **[solved_sql]** task_sql::pg_018: question=Mostre a soma mensal de Producao da fazenda Parousia. || sql=SELECT DATE_TRUNC('month', measure.date_record)::date AS mes,
       SUM(measure.value) AS soma_producao
FROM measure
JOIN kpi ON measure.id_kpi_mea = kpi.id
JOIN farm ON measure.farm_id = farm.id
WHERE kpi.name_kpi = 'Producao'
  AND farm.name = 'Parousia'
GROUP BY mes
ORDER BY mes; (Task: pg_018)
- **[stage_metrics]** task_metrics::pg_018: {"planner_ms": 3502.83, "sql_generator_ms": 2546.49, "executor_repair_ms": 115.59} (Task: pg_018)
- **[KPI ID]** Producao: 104 (Task: pg_019)
- **[solved_sql]** task_sql::pg_019: question=Pela view mensal, mostre a soma de Producao por lote em fevereiro de 2026. || sql=SELECT l.name AS lote,
       DATE_TRUNC('month', m.date_record)::date AS mes,
       SUM(m.value) AS soma_producao
FROM measure m
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'Producao'
  AND DATE_TRUNC('month', m.date_record)::date = '2026-02-01'
GROUP BY l.name, mes
ORDER BY mes; (Task: pg_019)
- **[stage_metrics]** task_metrics::pg_019: {"planner_ms": 3683.31, "sql_generator_ms": 2626.45, "executor_repair_ms": 107.8} (Task: pg_019)
- **[KPI ID]** Producao: 104 (Task: pg_020)
- **[Farm ID]** Parousia: 1 (Task: pg_020)
- **[solved_sql]** task_sql::pg_020: question=Pela view enriquecida, mostre a media de quality_score de Producao por lote na fazenda Parousia entre janeiro e fevereiro de 2026. || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_quality_score_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_020)
- **[stage_metrics]** task_metrics::pg_020: {"planner_ms": 3975.9, "sql_generator_ms": 3901.61, "executor_repair_ms": 108.64} (Task: pg_020)
- **[Farm ID]** Parousia: 1 (Task: pg_001)
- **[KPI ID]** Producao: 104 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Mostre a produção total da fazenda Parousia em 2026. || sql=SELECT SUM(m.value) AS producao_total_2026
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 3747.64, "sql_generator_ms": 4215.21, "executor_repair_ms": 110.87} (Task: pg_001)
- **[KPI ID]** Producao: 104 (Task: pg_002)
- **[Farm ID]** Parousia: 1 (Task: pg_002)
- **[solved_sql]** task_sql::pg_002: question=Mostre a produção total da fazenda Parousia em janeiro de 2026. || sql=SELECT SUM(m.value) AS total_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'; (Task: pg_002)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 3596.05, "sql_generator_ms": 4409.9, "executor_repair_llm_ms": 2585.49, "executor_repair_attempts": 2.0, "executor_repair_ms": 175.24} (Task: pg_002)
- **[Farm ID]** Parousia: 1 (Task: pg_003)
- **[KPI ID]** Producao: 104 (Task: pg_003)
- **[solved_sql]** task_sql::pg_003: question=Mostre a media de producao por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE k.name_kpi = 'Producao'
  AND f.name = 'Parousia'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_003)
- **[stage_metrics]** task_metrics::pg_003: {"planner_ms": 3980.94, "sql_generator_ms": 2955.64, "executor_repair_ms": 114.34} (Task: pg_003)
- **[KPI ID]** Producao: 104 (Task: pg_004)
- **[Farm ID]** Parousia: 1 (Task: pg_004)
- **[solved_sql]** task_sql::pg_004: question=Mostre a producao mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS producao_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
ORDER BY l.id, m.date_record DESC; (Task: pg_004)
- **[stage_metrics]** task_metrics::pg_004: {"planner_ms": 3550.93, "sql_generator_ms": 4643.64, "executor_repair_ms": 104.83} (Task: pg_004)
- **[Farm ID]** Parousia: 1 (Task: pg_005)
- **[KPI ID]** Producao: 104 (Task: pg_005)
- **[solved_sql]** task_sql::pg_005: question=Mostre a produção total da fazenda Parousia em fevereiro de 2026. || sql=SELECT SUM(m.value) AS total_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_005)
- **[stage_metrics]** task_metrics::pg_005: {"planner_ms": 3574.89, "sql_generator_ms": 4453.32, "executor_repair_llm_ms": 2592.54, "executor_repair_attempts": 2.0, "executor_repair_ms": 173.67} (Task: pg_005)
- **[Farm ID]** Parousia: 1 (Task: pg_006)
- **[KPI ID]** consumo_medio: 108 (Task: pg_006)
- **[solved_sql]** task_sql::pg_006: question=Qual lote teve a maior media de consumo_medio na fazenda Parousia em fevereiro de 2026? || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_consumo_medio_fev
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'consumo_medio'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY media_consumo_medio_fev DESC
LIMIT 1; (Task: pg_006)
- **[stage_metrics]** task_metrics::pg_006: {"planner_ms": 3824.5, "sql_generator_ms": 5566.18, "executor_repair_ms": 125.26} (Task: pg_006)
- **[KPI ID]** Feed Cost: 118 (Task: pg_007)
- **[Farm ID]** Parousia: 1 (Task: pg_007)
- **[solved_sql]** task_sql::pg_007: question=Mostre a media de Feed Cost por lote na fazenda Parousia em janeiro de 2026. || sql=SELECT l.name AS lote_name, AVG(m.value) AS media_feed_cost
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Cost'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_007)
- **[stage_metrics]** task_metrics::pg_007: {"planner_ms": 4073.81, "sql_generator_ms": 4896.43, "executor_repair_ms": 110.16} (Task: pg_007)
- **[Farm ID]** Parousia: 1 (Task: pg_008)
- **[Lote ID]** Lote D: 20 (Task: pg_008)
- **[solved_sql]** task_sql::pg_008: question=Mostre o DEL mais recente do lote D da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  m.value AS metric,
  m.date_record AS data
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'DEL'
  AND l.name = 'Lote D'
ORDER BY l.id, m.date_record DESC; (Task: pg_008)
- **[stage_metrics]** task_metrics::pg_008: {"planner_ms": 3328.22, "sql_generator_ms": 2742.33, "executor_repair_ms": 113.83} (Task: pg_008)
- **[KPI ID]** Feed Efficiency: 118 (Task: pg_009)
- **[Farm ID]** Parousia: 1 (Task: pg_009)
- **[solved_sql]** task_sql::pg_009: question=Mostre a media de Feed Efficiency por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_feed_efficiency
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Efficiency'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_009)
- **[stage_metrics]** task_metrics::pg_009: {"planner_ms": 4038.04, "sql_generator_ms": 4677.58, "executor_repair_ms": 99.43} (Task: pg_009)
- **[Farm ID]** Parousia: 1 (Task: pg_010)
- **[Lote ID]** Lote C: 19 (Task: pg_010)
- **[solved_sql]** task_sql::pg_010: question=Mostre o total de Marmitas do lote C da fazenda Parousia em janeiro e fevereiro de 2026. || sql=SELECT SUM(m.value) AS total_marmitas
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote C'
  AND k.name_kpi = 'Marmitas'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_010)
- **[stage_metrics]** task_metrics::pg_010: {"planner_ms": 3910.46, "sql_generator_ms": 2904.84, "executor_repair_ms": 113.01} (Task: pg_010)
- **[KPI ID]** preco_leite: 106 (Task: pg_011)
- **[Farm ID]** Parousia: 1 (Task: pg_011)
- **[solved_sql]** task_sql::pg_011: question=Mostre o preco_leite mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS preco_leite_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'preco_leite'
ORDER BY l.id, m.date_record DESC; (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_011: {"planner_ms": 3577.13, "sql_generator_ms": 4635.82, "executor_repair_ms": 117.47} (Task: pg_011)
- **[KPI ID]** vaca_mastite: 107 (Task: pg_012)
- **[Farm ID]** Parousia: 1 (Task: pg_012)
- **[solved_sql]** task_sql::pg_012: question=Utilizando o valor mais recente por lote, mostre o total de vaca_mastite na fazenda Parousia. || sql=SELECT SUM(latest.value) AS total_vacas_mastite_mais_recente
FROM (
  SELECT DISTINCT ON (l.id)
         l.id,
         m.value
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  JOIN public.lote l ON l.id = m.lote_id
  WHERE f.name = 'Parousia'
    AND k.name_kpi = 'vaca_mastite'
  ORDER BY l.id, m.date_record DESC
) latest; (Task: pg_012)
- **[stage_metrics]** task_metrics::pg_012: {"planner_ms": 3688.21, "sql_generator_ms": 4416.39, "executor_repair_ms": 181.24} (Task: pg_012)
- **[KPI ID]** fat: 104 (Task: pg_013)
- **[KPI ID]** pro: 105 (Task: pg_013)
- **[Farm ID]** Parousia: 1 (Task: pg_013)
- **[solved_sql]** task_sql::pg_013: question=Mostre as medias de gordura (fat) e proteina (pro) por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote,
       AVG(CASE WHEN k.name_kpi = 'fat' THEN m.value END) AS media_gordura_fev,
       AVG(CASE WHEN k.name_kpi = 'pro' THEN m.value END) AS media_proteina_fev
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi IN ('fat', 'pro')
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_013: {"planner_ms": 4656.7, "sql_generator_ms": 5313.29, "executor_repair_ms": 115.94} (Task: pg_013)
- **[KPI ID]** Total Feed Cost: 106 (Task: pg_014)
- **[Farm ID]** Parousia: 1 (Task: pg_014)
- **[solved_sql]** task_sql::pg_014: question=Liste os 3 maiores valores de Total Feed Cost da fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote,
       m.date_record AS data,
       m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Total Feed Cost'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
ORDER BY m.value DESC, m.date_record DESC
FETCH FIRST 3 ROWS ONLY; (Task: pg_014)
- **[stage_metrics]** task_metrics::pg_014: {"planner_ms": 4285.05, "sql_generator_ms": 5462.96, "executor_repair_ms": 103.03} (Task: pg_014)
- **[KPI ID]** Producao: 104 (Task: pg_015)
- **[Farm ID]** Parousia: 1 (Task: pg_015)
- **[Lote ID]** Lote A: 17 (Task: pg_015)
- **[Lote ID]** Lote B: 18 (Task: pg_015)
- **[solved_sql]** task_sql::pg_015: question=Qual a diferenca da producao total entre Lote A e Lote B na fazenda Parousia em fevereiro de 2026 (A menos B)? || sql=WITH prod AS (
  SELECT l.name AS lote,
         SUM(m.value) AS soma_producao
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  JOIN public.lote l ON l.id = m.lote_id
  WHERE f.name = 'Parousia'
    AND k.name_kpi = 'Producao'
    AND l.name IN ('Lote A', 'Lote B')
    AND m.date_record >= DATE '2026-02-01'
    AND m.date_record < DATE '2026-03-01'
  GROUP BY l.name
)
SELECT (SELECT soma_producao FROM prod WHERE lote = 'Lote A') - 
       (SELECT soma_producao FROM prod WHERE lote = 'Lote B') AS diferenca_a_menos_b; (Task: pg_015)
- **[stage_metrics]** task_metrics::pg_015: {"planner_ms": 4370.15, "sql_generator_ms": 3628.01, "executor_repair_llm_ms": 3378.83, "executor_repair_attempts": 2.0, "executor_repair_ms": 6941.99} (Task: pg_015)
- **[KPI ID]** Producao: 104 (Task: pg_016)
- **[Farm ID]** Parousia: 1 (Task: pg_016)
- **[solved_sql]** task_sql::pg_016: question=Quantas medicoes de Producao existem por lote na fazenda Parousia? || sql=SELECT l.name AS lote,
       COUNT(m.id) AS count
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
GROUP BY l.name
ORDER BY l.name; (Task: pg_016)
- **[stage_metrics]** task_metrics::pg_016: {"planner_ms": 3441.07, "sql_generator_ms": 2482.98, "executor_repair_ms": 121.98} (Task: pg_016)
- **[KPI]** gordura: fat (Task: pg_017)
- **[KPI]** proteina: pro (Task: pg_017)
- **[KPI]** preco: preco_leite (Task: pg_017)
- **[solved_sql]** task_sql::pg_017: question=Mostre o valor mais recente dos atributos gordura, proteina e preco da tabela dado_complementar. || sql=SELECT DISTINCT ON (dc.atributo)
  dc.atributo,
  dc.value AS valor_mais_recente,
  dc.data_ref AS data_ref
FROM public.dado_complementar dc
WHERE dc.atributo IN ('gordura', 'proteina', 'preco')
ORDER BY dc.atributo, dc.data_ref DESC; (Task: pg_017)
- **[stage_metrics]** task_metrics::pg_017: {"planner_ms": 3111.67, "sql_generator_ms": 2484.14, "executor_repair_ms": 113.57} (Task: pg_017)
- **[Farm ID]** Parousia: 1 (Task: pg_018)
- **[KPI ID]** Producao: 104 (Task: pg_018)
- **[solved_sql]** task_sql::pg_018: question=Mostre a soma mensal de Producao da fazenda Parousia. || sql=SELECT DATE_TRUNC('month', measure.date_record)::date AS mes,
       SUM(measure.value) AS soma_producao
FROM measure
JOIN kpi ON measure.id_kpi_mea = kpi.id
JOIN farm ON measure.farm_id = farm.id
WHERE kpi.name_kpi = 'Producao'
  AND farm.name = 'Parousia'
GROUP BY mes
ORDER BY mes; (Task: pg_018)
- **[stage_metrics]** task_metrics::pg_018: {"planner_ms": 3553.23, "sql_generator_ms": 2543.02, "executor_repair_ms": 123.09} (Task: pg_018)
- **[KPI ID]** Producao: 104 (Task: pg_019)
- **[solved_sql]** task_sql::pg_019: question=Pela view mensal, mostre a soma de Producao por lote em fevereiro de 2026. || sql=SELECT l.name AS lote,
       DATE_TRUNC('month', m.date_record)::date AS mes,
       SUM(m.value) AS soma_producao
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE k.name_kpi = 'Producao'
  AND DATE_TRUNC('month', m.date_record)::date = '2026-02-01'
GROUP BY l.name, mes
ORDER BY l.name, mes; (Task: pg_019)
- **[stage_metrics]** task_metrics::pg_019: {"planner_ms": 3804.37, "sql_generator_ms": 4748.63, "executor_repair_ms": 111.96} (Task: pg_019)
- **[KPI ID]** Producao: 104 (Task: pg_020)
- **[Farm ID]** Parousia: 1 (Task: pg_020)
- **[solved_sql]** task_sql::pg_020: question=Pela view enriquecida, mostre a media de quality_score de Producao por lote na fazenda Parousia entre janeiro e fevereiro de 2026. || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_quality_score_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_020)
- **[stage_metrics]** task_metrics::pg_020: {"planner_ms": 4124.16, "sql_generator_ms": 4466.07, "executor_repair_ms": 109.45} (Task: pg_020)
- **[Farm ID]** Parousia: 1 (Task: pg_001)
- **[KPI ID]** Producao: 104 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Mostre a produção total da fazenda Parousia em 2026. || sql=SELECT SUM(m.value) AS producao_total_2026
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 3636.17, "sql_generator_ms": 4053.4, "executor_repair_ms": 118.27} (Task: pg_001)
- **[KPI ID]** Producao: 104 (Task: pg_002)
- **[Farm ID]** Parousia: 1 (Task: pg_002)
- **[solved_sql]** task_sql::pg_002: question=Mostre a produção total da fazenda Parousia em janeiro de 2026. || sql=SELECT SUM(m.value) AS producao_total
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'; (Task: pg_002)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 3495.27, "sql_generator_ms": 4212.33, "executor_repair_ms": 106.69} (Task: pg_002)
- **[Farm ID]** Parousia: 1 (Task: pg_003)
- **[KPI ID]** Producao: 104 (Task: pg_003)
- **[solved_sql]** task_sql::pg_003: question=Mostre a media de producao por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_003)
- **[stage_metrics]** task_metrics::pg_003: {"planner_ms": 3924.71, "sql_generator_ms": 4572.15, "executor_repair_ms": 116.44} (Task: pg_003)
- **[KPI ID]** Producao: 104 (Task: pg_004)
- **[Farm ID]** Parousia: 1 (Task: pg_004)
- **[solved_sql]** task_sql::pg_004: question=Mostre a producao mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS producao_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
ORDER BY l.id, m.date_record DESC; (Task: pg_004)
- **[stage_metrics]** task_metrics::pg_004: {"planner_ms": 3493.48, "sql_generator_ms": 4547.8, "executor_repair_ms": 122.87} (Task: pg_004)
- **[Farm ID]** Parousia: 1 (Task: pg_005)
- **[KPI ID]** Producao: 104 (Task: pg_005)
- **[solved_sql]** task_sql::pg_005: question=Mostre a produção total da fazenda Parousia em fevereiro de 2026. || sql=SELECT SUM(m.value) AS producao_total
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_005)
- **[stage_metrics]** task_metrics::pg_005: {"planner_ms": 3394.8, "sql_generator_ms": 2648.99, "executor_repair_ms": 123.62} (Task: pg_005)
- **[Farm ID]** Parousia: 1 (Task: pg_006)
- **[KPI ID]** consumo_medio: 108 (Task: pg_006)
- **[solved_sql]** task_sql::pg_006: question=Qual lote teve a maior media de consumo_medio na fazenda Parousia em fevereiro de 2026? || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_consumo_medio_fev
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'consumo_medio'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY media_consumo_medio_fev DESC
LIMIT 1; (Task: pg_006)
- **[stage_metrics]** task_metrics::pg_006: {"planner_ms": 3982.01, "sql_generator_ms": 3035.57, "executor_repair_ms": 116.07} (Task: pg_006)
- **[KPI ID]** Feed Cost: 117 (Task: pg_007)
- **[Farm ID]** Parousia: 1 (Task: pg_007)
- **[solved_sql]** task_sql::pg_007: question=Mostre a media de Feed Cost por lote na fazenda Parousia em janeiro de 2026. || sql=SELECT l.name AS lote_name, AVG(m.value) AS media_feed_cost
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Cost'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_007)
- **[stage_metrics]** task_metrics::pg_007: {"planner_ms": 3932.42, "sql_generator_ms": 4658.53, "executor_repair_ms": 109.38} (Task: pg_007)
- **[Farm ID]** Parousia: 1 (Task: pg_008)
- **[Lote ID]** Lote D: 20 (Task: pg_008)
- **[solved_sql]** task_sql::pg_008: question=Mostre o DEL mais recente do lote D da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  m.value AS metric,
  m.date_record AS data
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'DEL'
  AND l.name = 'Lote D'
ORDER BY l.id, m.date_record DESC; (Task: pg_008)
- **[stage_metrics]** task_metrics::pg_008: {"planner_ms": 3368.86, "sql_generator_ms": 2675.87, "executor_repair_ms": 106.67} (Task: pg_008)
- **[KPI ID]** Feed Efficiency: 117 (Task: pg_009)
- **[Farm ID]** Parousia: 1 (Task: pg_009)
- **[solved_sql]** task_sql::pg_009: question=Mostre a media de Feed Efficiency por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_feed_efficiency
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Efficiency'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_009)
- **[stage_metrics]** task_metrics::pg_009: {"planner_ms": 3980.98, "sql_generator_ms": 4271.75, "executor_repair_ms": 110.43} (Task: pg_009)
- **[KPI ID]** Marmitas: 117 (Task: pg_010)
- **[Farm ID]** Parousia: 1 (Task: pg_010)
- **[Lote ID]** Lote C: 19 (Task: pg_010)
- **[solved_sql]** task_sql::pg_010: question=Mostre o total de Marmitas do lote C da fazenda Parousia em janeiro e fevereiro de 2026. || sql=SELECT SUM(m.value) AS total_marmitas
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote C'
  AND k.name_kpi = 'Marmitas'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_010)
- **[stage_metrics]** task_metrics::pg_010: {"planner_ms": 3951.54, "sql_generator_ms": 2941.92, "executor_repair_ms": 112.54} (Task: pg_010)
- **[KPI ID]** preco_leite: 106 (Task: pg_011)
- **[Farm ID]** Parousia: 1 (Task: pg_011)
- **[solved_sql]** task_sql::pg_011: question=Mostre o preco_leite mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS preco_leite_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'preco_leite'
ORDER BY l.id, m.date_record DESC; (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_011: {"planner_ms": 3508.77, "sql_generator_ms": 4627.09, "executor_repair_ms": 110.73} (Task: pg_011)
- **[KPI ID]** vaca_mastite: 107 (Task: pg_012)
- **[Farm ID]** Parousia: 1 (Task: pg_012)
- **[solved_sql]** task_sql::pg_012: question=Utilizando o valor mais recente por lote, mostre o total de vaca_mastite na fazenda Parousia. || sql=SELECT SUM(latest.value) AS total_vacas_mastite_mais_recente
FROM (
  SELECT DISTINCT ON (l.id)
         l.id,
         m.value
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  JOIN public.lote l ON l.id = m.lote_id
  WHERE f.name = 'Parousia'
    AND k.name_kpi = 'vaca_mastite'
  ORDER BY l.id, m.date_record DESC
) latest; (Task: pg_012)
- **[stage_metrics]** task_metrics::pg_012: {"planner_ms": 3632.86, "sql_generator_ms": 4329.81, "executor_repair_ms": 173.39} (Task: pg_012)
- **[KPI ID]** fat: 104 (Task: pg_013)
- **[KPI ID]** pro: 105 (Task: pg_013)
- **[Farm ID]** Parousia: 1 (Task: pg_013)
- **[solved_sql]** task_sql::pg_013: question=Mostre as medias de gordura (fat) e proteina (pro) por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote,
       AVG(CASE WHEN k.name_kpi = 'fat' THEN m.value END) AS media_gordura_fev,
       AVG(CASE WHEN k.name_kpi = 'pro' THEN m.value END) AS media_proteina_fev
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi IN ('fat', 'pro')
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_013: {"planner_ms": 4380.98, "sql_generator_ms": 5251.91, "executor_repair_ms": 109.38} (Task: pg_013)
- **[KPI ID]** Total Feed Cost: 104 (Task: pg_014)
- **[Farm ID]** Parousia: 1 (Task: pg_014)
- **[solved_sql]** task_sql::pg_014: question=Liste os 3 maiores valores de Total Feed Cost da fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote,
       m.date_record AS data,
       m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Total Feed Cost'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
ORDER BY m.value DESC, m.date_record DESC
FETCH FIRST 3 ROWS ONLY; (Task: pg_014)
- **[stage_metrics]** task_metrics::pg_014: {"planner_ms": 4189.13, "sql_generator_ms": 4180.72, "executor_repair_ms": 106.1} (Task: pg_014)
- **[KPI ID]** Producao: 104 (Task: pg_015)
- **[Farm ID]** Parousia: 1 (Task: pg_015)
- **[Lote ID]** Lote A: 17 (Task: pg_015)
- **[Lote ID]** Lote B: 18 (Task: pg_015)
- **[solved_sql]** task_sql::pg_015: question=Qual a diferenca da producao total entre Lote A e Lote B na fazenda Parousia em fevereiro de 2026 (A menos B)? || sql=WITH prod AS (
  SELECT l.name AS lote,
         SUM(m.value) AS soma_producao
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  JOIN public.lote l ON l.id = m.lote_id
  WHERE f.name = 'Parousia'
    AND k.name_kpi = 'Producao'
    AND l.name IN ('Lote A', 'Lote B')
    AND m.date_record >= DATE '2026-02-01'
    AND m.date_record < DATE '2026-03-01'
  GROUP BY l.name
)
SELECT (SELECT soma_producao FROM prod WHERE lote = 'Lote A') - 
       (SELECT soma_producao FROM prod WHERE lote = 'Lote B') AS diferenca_a_menos_b; (Task: pg_015)
- **[stage_metrics]** task_metrics::pg_015: {"planner_ms": 4537.57, "sql_generator_ms": 6023.54, "executor_repair_llm_ms": 3297.92, "executor_repair_attempts": 2.0, "executor_repair_ms": 6817.24} (Task: pg_015)
- **[KPI ID]** Producao: 104 (Task: pg_016)
- **[Farm ID]** Parousia: 1 (Task: pg_016)
- **[solved_sql]** task_sql::pg_016: question=Quantas medicoes de Producao existem por lote na fazenda Parousia? || sql=SELECT l.name AS lote,
       COUNT(*) AS quantidade_medicoes_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
GROUP BY l.name
ORDER BY l.name; (Task: pg_016)
- **[stage_metrics]** task_metrics::pg_016: {"planner_ms": 3315.75, "sql_generator_ms": 2571.87, "executor_repair_ms": 125.6} (Task: pg_016)
- **[attribute]** gordura: preco (Task: pg_017)
- **[attribute]** proteina: preco (Task: pg_017)
- **[attribute]** preco: preco (Task: pg_017)
- **[solved_sql]** task_sql::pg_017: question=Mostre o valor mais recente dos atributos gordura, proteina e preco da tabela dado_complementar. || sql=SELECT DISTINCT ON (dc.atributo)
  dc.atributo,
  dc.value AS valor_mais_recente,
  dc.data_ref AS data_ref
FROM public.dado_complementar dc
WHERE dc.atributo IN ('gordura', 'proteina', 'preco')
ORDER BY dc.atributo, dc.data_ref DESC; (Task: pg_017)
- **[stage_metrics]** task_metrics::pg_017: {"planner_ms": 3055.14, "sql_generator_ms": 2434.69, "executor_repair_ms": 110.29} (Task: pg_017)
- **[Farm ID]** Parousia: 1 (Task: pg_018)
- **[KPI ID]** Producao: 104 (Task: pg_018)
- **[solved_sql]** task_sql::pg_018: question=Mostre a soma mensal de Producao da fazenda Parousia. || sql=SELECT DATE_TRUNC('month', measure.date_record)::date AS mes,
       SUM(measure.value) AS soma_producao
FROM measure
JOIN kpi ON measure.id_kpi_mea = kpi.id
JOIN farm ON measure.farm_id = farm.id
WHERE kpi.name_kpi = 'Producao'
  AND farm.name = 'Parousia'
GROUP BY mes
ORDER BY mes; (Task: pg_018)
- **[stage_metrics]** task_metrics::pg_018: {"planner_ms": 3497.05, "sql_generator_ms": 2514.44, "executor_repair_ms": 118.85} (Task: pg_018)
- **[KPI ID]** Producao: 104 (Task: pg_019)
- **[solved_sql]** task_sql::pg_019: question=Pela view mensal, mostre a soma de Producao por lote em fevereiro de 2026. || sql=SELECT l.name AS lote,
       DATE_TRUNC('month', m.date_record)::date AS mes,
       SUM(m.value) AS soma_producao
FROM measure m
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'Producao'
  AND DATE_TRUNC('month', m.date_record)::date = '2026-02-01'
GROUP BY l.name, mes
ORDER BY l.name, mes; (Task: pg_019)
- **[stage_metrics]** task_metrics::pg_019: {"planner_ms": 3667.95, "sql_generator_ms": 2748.04, "executor_repair_ms": 113.07} (Task: pg_019)
- **[KPI ID]** Producao: 104 (Task: pg_020)
- **[Farm ID]** Parousia: 1 (Task: pg_020)
- **[solved_sql]** task_sql::pg_020: question=Pela view enriquecida, mostre a media de quality_score de Producao por lote na fazenda Parousia entre janeiro e fevereiro de 2026. || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_quality_score_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_020)
- **[stage_metrics]** task_metrics::pg_020: {"planner_ms": 3771.77, "sql_generator_ms": 5057.14, "executor_repair_ms": 111.75} (Task: pg_020)
- **[Lote ID]** Lote A: 17 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Mostre os valores diários de volume produzido no Lote A entre 1 e 7 de janeiro de 2026. || sql=SELECT measure.date_record, SUM(measure.value) AS volume_produzido
FROM measure
JOIN lote ON measure.lote_id = lote.id
JOIN kpi ON measure.id_kpi_mea = kpi.id
WHERE lote.name = 'Lote A'
  AND measure.date_record >= DATE '2026-01-01'
  AND measure.date_record < DATE '2026-01-08'
GROUP BY measure.date_record
ORDER BY measure.date_record; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 3488.0, "sql_generator_ms": 4215.86, "executor_repair_ms": 120.73} (Task: pg_001)
- **[Lote ID]** Lote B: 18 (Task: pg_002)
- **[solved_sql]** task_sql::pg_002: question=Mostre os valores diários de volume produzido no Lote B entre 1 e 7 de janeiro de 2026. || sql=SELECT measure.date_record, SUM(measure.value) AS volume_produzido
FROM measure
JOIN lote ON measure.lote_id = lote.id
JOIN kpi ON measure.id_kpi_mea = kpi.id
WHERE lote.name = 'Lote B'
  AND measure.date_record >= DATE '2026-01-01'
  AND measure.date_record < DATE '2026-01-08'
GROUP BY measure.date_record
ORDER BY measure.date_record; (Task: pg_002)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 3484.57, "sql_generator_ms": 4255.1, "executor_repair_ms": 126.78} (Task: pg_002)
- **[Lote ID]** Lote C: 19 (Task: pg_003)
- **[solved_sql]** task_sql::pg_003: question=Mostre os valores diários de ingestão no Lote C entre 1 e 7 de fevereiro de 2026. || sql=SELECT l.name AS lote,
       m.date_record,
       SUM(m.value) AS ingestao_diaria
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
WHERE l.name = 'Lote C'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-02-08'
GROUP BY l.name, m.date_record
ORDER BY m.date_record; (Task: pg_003)
- **[stage_metrics]** task_metrics::pg_003: {"planner_ms": 3587.38, "sql_generator_ms": 4373.45, "executor_repair_ms": 114.46} (Task: pg_003)
- **[Lote ID]** Lote E: 19 (Task: pg_004)
- **[solved_sql]** task_sql::pg_004: question=Mostre os valores diários de ingestão no Lote E entre 1 e 7 de fevereiro de 2026. || sql=SELECT l.name AS lote,
       m.date_record,
       SUM(m.value) AS ingestao_diaria
FROM measure m
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE l.name = 'Lote E'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-02-08'
GROUP BY l.name, m.date_record
ORDER BY l.name, m.date_record; (Task: pg_004)
- **[stage_metrics]** task_metrics::pg_004: {"planner_ms": 3466.12, "sql_generator_ms": 2829.13, "executor_repair_ms": 122.42} (Task: pg_004)
- **[Lote ID]** Lote A: 17 (Task: pg_005)
- **[solved_sql]** task_sql::pg_005: question=Qual foi a média de volume produzido no Lote A em fevereiro de 2026? || sql=SELECT l.name AS lote, AVG(m.value) AS media_volume_produzido
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
WHERE l.name = 'Lote A'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name; (Task: pg_005)
- **[stage_metrics]** task_metrics::pg_005: {"planner_ms": 3717.01, "sql_generator_ms": 6265.81, "executor_repair_llm_ms": 2645.19, "executor_repair_attempts": 4.0, "executor_repair_ms": 121.38} (Task: pg_005)
- **[Lote ID]** Lote B: 18 (Task: pg_006)
- **[solved_sql]** task_sql::pg_006: question=Qual foi a média de volume produzido no Lote B em fevereiro de 2026? || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_volume_produzido
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
WHERE l.name = 'Lote B'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name; (Task: pg_006)
- **[stage_metrics]** task_metrics::pg_006: {"planner_ms": 3753.44, "sql_generator_ms": 4045.88, "executor_repair_ms": 118.04} (Task: pg_006)
- **[Lote ID]** Lote A: 17 (Task: pg_007)
- **[KPI ID]** Producao: 104 (Task: pg_007)
- **[solved_sql]** task_sql::pg_007: question=Qual foi o total de volume produzido no Lote A em fevereiro de 2026? || sql=SELECT m.value, m.date_record, l.name AS lote_name, k.name_kpi AS kpi_name
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Aroeira'
  AND l.name = 'Lote A'
  AND k.name_kpi = 'volume_produzido'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
LIMIT 5; (Task: pg_007)
- **[stage_metrics]** task_metrics::pg_007: {"planner_ms": 3934.83, "sql_generator_ms": 4955.21, "executor_repair_llm_ms": 3203.53, "executor_repair_attempts": 4.0, "executor_repair_ms": 12885.5, "executor_empty_accepted": 1.0} (Task: pg_007)
- **[Lote ID]** Lote C: 19 (Task: pg_008)
- **[solved_sql]** task_sql::pg_008: question=Qual foi o total de ingestão no Lote C em fevereiro de 2026? || sql=SELECT SUM(m.value) AS total_ingestao
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
WHERE l.name = 'Lote C'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_008)
- **[stage_metrics]** task_metrics::pg_008: {"planner_ms": 3595.1, "sql_generator_ms": 2492.56, "executor_repair_ms": 110.18} (Task: pg_008)
- **[Lote ID]** Lote E: 19 (Task: pg_009)
- **[solved_sql]** task_sql::pg_009: question=Qual foi o maior valor de faturamento com leite no Lote E em fevereiro de 2026? || sql=SELECT m.value, m.date_record, l.name
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE l.name = 'Lote E'
  AND k.name_kpi = 'faturamento'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
LIMIT 5; (Task: pg_009)
- **[stage_metrics]** task_metrics::pg_009: {"planner_ms": 3653.95, "sql_generator_ms": 4486.67, "executor_repair_llm_ms": 2636.4, "executor_repair_attempts": 4.0, "executor_repair_ms": 10818.01, "executor_empty_accepted": 1.0} (Task: pg_009)
- **[Lote ID]** Lote E: 19 (Task: pg_010)
- **[solved_sql]** task_sql::pg_010: question=Qual foi o menor valor de faturamento com leite no Lote E em fevereiro de 2026? || sql=SELECT MIN(m.value) AS menor_faturamento_com_leite
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
WHERE l.name = 'Lote E'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
  AND m.id_kpi_mea = 113; (Task: pg_010)
- **[stage_metrics]** task_metrics::pg_010: {"planner_ms": 3370.95, "sql_generator_ms": 5601.05, "executor_repair_llm_ms": 2598.6, "executor_repair_attempts": 4.0, "executor_repair_ms": 110.2} (Task: pg_010)
- **[KPI ID]** volume_produzido: 117 (Task: pg_011)
- **[Lote ID]** Lote A: 17 (Task: pg_011)
- **[solved_sql]** task_sql::pg_011: question=Quantos registros de volume produzido existem no Lote A em fevereiro de 2026? || sql=SELECT COUNT(m.id) AS count
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE l.name = 'Lote A'
  AND k.name_kpi = 'volume_produzido'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_011: {"planner_ms": 3528.17, "sql_generator_ms": 4507.62, "executor_repair_ms": 120.8} (Task: pg_011)
- **[Lote ID]** Lote C: 19 (Task: pg_012)
- **[solved_sql]** task_sql::pg_012: question=Quantos registros de ingestão existem no Lote C em fevereiro de 2026? || sql=SELECT COUNT(*) AS count_registros
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
WHERE l.name = 'Lote C'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_012)
- **[stage_metrics]** task_metrics::pg_012: {"planner_ms": 3557.04, "sql_generator_ms": 3706.48, "executor_repair_ms": 111.74} (Task: pg_012)
- **[Lote ID]** Lote C: 19 (Task: pg_013)
- **[Lote ID]** Lote A: 17 (Task: pg_013)
- **[solved_sql]** task_sql::pg_013: question=Qual foi a média de ingestão por lote em fevereiro de 2026? || sql=SELECT AVG(m.value) AS media_ingestao, l.name AS lote_name
FROM measure m
JOIN lote l ON l.id = m.lote_id
WHERE m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY lote_name; (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_013: {"planner_ms": 3735.96, "sql_generator_ms": 4981.57, "executor_repair_llm_ms": 2610.75, "executor_repair_attempts": 4.0, "executor_repair_ms": 106.11} (Task: pg_013)
- **[KPI ID]** volume_produzido: 117 (Task: pg_014)
- **[solved_sql]** task_sql::pg_014: question=Qual foi o total de volume produzido por lote em fevereiro de 2026? || sql=SELECT m.lote_id, l.name AS lote, SUM(m.value) AS total_volume
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
WHERE m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY m.lote_id, l.name
ORDER BY total_volume DESC; (Task: pg_014)
- **[stage_metrics]** task_metrics::pg_014: {"planner_ms": 3408.25, "sql_generator_ms": 6485.7, "executor_repair_llm_ms": 2755.97, "executor_repair_attempts": 4.0, "executor_repair_ms": 118.78} (Task: pg_014)
- **[KPI ID]** volume_produzido: 117 (Task: pg_015)
- **[solved_sql]** task_sql::pg_015: question=Qual foi o valor mais recente de volume produzido de cada lote? || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS volume_produzido_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'Volume'
ORDER BY l.id, m.date_record DESC; (Task: pg_015)
- **[stage_metrics]** task_metrics::pg_015: {"planner_ms": 3522.67, "sql_generator_ms": 4020.95, "executor_repair_llm_ms": 2591.61, "executor_repair_attempts": 4.0, "executor_repair_ms": 10784.42, "executor_empty_accepted": 1.0} (Task: pg_015)
- **[KPI ID]** Ingestão: 105 (Task: pg_016)
- **[Lote ID]** Lote A: 17 (Task: pg_016)
- **[Lote ID]** Lote B: 18 (Task: pg_016)
- **[Lote ID]** Lote C: 19 (Task: pg_016)
- **[solved_sql]** task_sql::pg_016: question=Qual foi o valor mais recente de ingestão de cada lote? || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS valor,
  m.date_record AS data
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
ORDER BY l.id, m.date_record DESC; (Task: pg_016)
- **[stage_metrics]** task_metrics::pg_016: {"planner_ms": 2863.49, "sql_generator_ms": 3610.85, "executor_repair_ms": 113.53} (Task: pg_016)
- **[KPI]** venda_litro: preco_leite (Task: pg_017)
- **[Lote ID]** Lote A: 17 (Task: pg_017)
- **[Lote ID]** Lote B: 18 (Task: pg_017)
- **[Lote ID]** Lote C: 19 (Task: pg_017)
- **[solved_sql]** task_sql::pg_017: question=Mostre os valores mais recentes de venda do litro por lote. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS valor,
  m.date_record AS data
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'venda do litro'
ORDER BY l.id, m.date_record DESC; (Task: pg_017)
- **[stage_metrics]** task_metrics::pg_017: {"planner_ms": 3131.83, "sql_generator_ms": 3076.86, "executor_repair_ms": 12128.86, "executor_repair_llm_ms": 2821.78, "executor_repair_attempts": 4.0, "executor_empty_accepted": 1.0} (Task: pg_017)
- **[KPI]** faturamento_leite: Desperdicio Faturamento (Task: pg_018)
- **[Lote ID]** Lote A: 17 (Task: pg_018)
- **[Lote ID]** Lote B: 18 (Task: pg_018)
- **[Lote ID]** Lote C: 19 (Task: pg_018)
- **[solved_sql]** task_sql::pg_018: question=Mostre os valores mais recentes de faturamento com leite por lote. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS faturamento_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'Faturamento com leite'
ORDER BY l.id, m.date_record DESC; (Task: pg_018)
- **[stage_metrics]** task_metrics::pg_018: {"planner_ms": 3110.49, "sql_generator_ms": 4007.85, "executor_repair_llm_ms": 2431.17, "executor_repair_attempts": 4.0, "executor_repair_ms": 10066.73, "executor_empty_accepted": 1.0} (Task: pg_018)
- **[KPI ID]** volume_produzido: 117 (Task: pg_019)
- **[solved_sql]** task_sql::pg_019: question=Quais lotes têm valor mais recente de volume produzido maior que 2400? || sql=SELECT DISTINCT ON (m.lote_id)
  l.name AS lote,
  m.value AS volume_produzido_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE k.name_kpi = 'volume produzido'
ORDER BY m.lote_id, m.date_record DESC; (Task: pg_019)
- **[stage_metrics]** task_metrics::pg_019: {"planner_ms": 3111.51, "sql_generator_ms": 5164.34, "executor_repair_llm_ms": 3440.39, "executor_repair_attempts": 4.0, "executor_repair_ms": 13645.45, "executor_empty_accepted": 1.0} (Task: pg_019)
- **[KPI ID]** Ingestão: 105 (Task: pg_020)
- **[solved_sql]** task_sql::pg_020: question=Quais lotes têm valor mais recente de ingestão maior que 30? || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS valor,
  m.date_record AS data
FROM public.measure m
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE k.name_kpi = 'ingest'
  AND m.value > 30
ORDER BY l.id, m.date_record DESC; (Task: pg_020)
- **[stage_metrics]** task_metrics::pg_020: {"planner_ms": 3618.34, "sql_generator_ms": 2664.73, "executor_repair_llm_ms": 2854.93, "executor_repair_attempts": 4.0, "executor_repair_ms": 12355.0, "executor_empty_accepted": 1.0} (Task: pg_020)
- **[solved_sql]** task_sql::pg_021: question=Quantos registros existem para cada indicador complementar? || sql=SELECT 
  l.name AS lote,
  k.name_kpi AS indicador_complementar,
  COUNT(*) AS count_records
FROM 
  public.measure m
JOIN 
  public.lote l ON l.id = m.lote_id
JOIN 
  public.kpi k ON k.id = m.id_kpi_mea
GROUP BY 
  l.name, k.name_kpi
ORDER BY 
  l.name, k.name_kpi; (Task: pg_021)
- **[stage_metrics]** task_metrics::pg_021: {"planner_ms": 3339.4, "sql_generator_ms": 2703.95, "executor_repair_ms": 122.97} (Task: pg_021)
- **[solved_sql]** task_sql::pg_022: question=Qual é a média de valor de cada indicador complementar? || sql=SELECT 
  k.name_kpi AS indicador,
  l.name AS lote,
  AVG(m.value) AS media_valor
FROM 
  public.measure m
JOIN 
  public.kpi k ON k.id = m.id_kpi_mea
JOIN 
  public.lote l ON l.id = m.lote_id
GROUP BY 
  k.name_kpi, l.name
ORDER BY 
  k.name_kpi, l.name; (Task: pg_022)
- **[stage_metrics]** task_metrics::pg_022: {"planner_ms": 3239.9, "sql_generator_ms": 3530.82, "executor_repair_llm_ms": 2660.73, "executor_repair_attempts": 2.0, "executor_repair_ms": 118.67} (Task: pg_022)
- **[lote_id]** Lote A: 17 (Task: pg_023)
- **[lote_id]** Lote B: 18 (Task: pg_023)
- **[lote_id]** Lote C: 19 (Task: pg_023)
- **[solved_sql]** task_sql::pg_023: question=Qual é o maior valor já registrado para cada indicador complementar? || sql=WITH recent_measures AS (
    SELECT 
        m.lote_id,
        m.value AS feed_efficiency_mais_recente,
        m.date_record AS data_registro
    FROM 
        public.measure m
    JOIN 
        public.farm f ON f.id = m.farm_id
    JOIN 
        public.kpi k ON k.id = m.id_kpi_mea
    WHERE 
        f.name = 'Aroeira'
        AND k.name_kpi = 'Feed Efficiency'
    ORDER BY 
        m.lote_id, m.date_record DESC
)
SELECT 
    l.name AS lote,
    rm.feed_efficiency_mais_recente,
    rm.data_registro
FROM 
    recent_measures rm
JOIN 
    public.lote l ON l.id = rm.lote_id
GROUP BY 
    l.name, rm.feed_efficiency_mais_recente, rm.data_registro
ORDER BY 
    l.name, rm.data_registro DESC; (Task: pg_023)
- **[stage_metrics]** task_metrics::pg_023: {"planner_ms": 2986.67, "sql_generator_ms": 3312.17, "executor_repair_llm_ms": 3238.1, "executor_repair_attempts": 2.0, "executor_repair_ms": 6752.52, "executor_empty_accepted": 1.0} (Task: pg_023)
- **[solved_sql]** task_sql::pg_024: question=Qual é o menor valor já registrado para cada indicador complementar? || sql=SELECT l.name AS lote,
       m.value AS del_mais_recente,
       m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Aroeira'
  AND k.name_kpi = 'DEL'
ORDER BY l.id, m.date_record DESC; (Task: pg_024)
- **[stage_metrics]** task_metrics::pg_024: {"planner_ms": 3247.95, "sql_generator_ms": 4498.22, "executor_repair_llm_ms": 2488.24, "executor_repair_attempts": 2.0, "executor_repair_ms": 5217.09, "executor_empty_accepted": 1.0} (Task: pg_024)
- **[stage_metrics]** task_metrics::pg_025: {"planner_ms": 2992.86, "sql_generator_ms": 5801.25, "executor_repair_llm_ms": 2576.33, "executor_repair_attempts": 2.0, "executor_repair_ms": 51.07} (Task: pg_025)
- **[stage_metrics]** task_metrics::pg_026: {"planner_ms": 3158.24, "sql_generator_ms": 2541.97, "executor_repair_ms": 54.56} (Task: pg_026)
- **[stage_metrics]** task_metrics::pg_027: {"planner_ms": 2079.83, "sql_generator_ms": 2479.61, "executor_repair_llm_ms": 2869.94, "executor_repair_attempts": 2.0, "executor_repair_ms": 5726.02} (Task: pg_027)
- **[stage_metrics]** task_metrics::pg_028: {"planner_ms": 2089.47, "sql_generator_ms": 3252.15, "executor_repair_llm_ms": 2872.05, "executor_repair_attempts": 2.0, "executor_repair_ms": 61.21} (Task: pg_028)
- **[stage_metrics]** task_metrics::pg_029: {"planner_ms": 3884.39, "sql_generator_ms": 5789.33, "executor_repair_ms": 57.25, "executor_repair_llm_ms": 2635.51, "executor_repair_attempts": 4.0} (Task: pg_029)
- **[stage_metrics]** task_metrics::pg_030: {"planner_ms": 3824.64, "sql_generator_ms": 2716.31, "executor_repair_ms": 56.3} (Task: pg_030)
- **[KPI ID]** Producao: 104 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Mostre a produção total da fazenda Parousia em 2026. || sql=SELECT SUM(m.value) AS producao_total_2026
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 3922.83, "sql_generator_ms": 2703.71, "executor_repair_ms": 111.75} (Task: pg_001)
- **[KPI ID]** Producao: 104 (Task: pg_002)
- **[Farm ID]** Parousia: 1 (Task: pg_002)
- **[solved_sql]** task_sql::pg_002: question=Mostre a produção total da fazenda Parousia em janeiro de 2026. || sql=SELECT SUM(m.value) AS total_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'; (Task: pg_002)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 3577.02, "sql_generator_ms": 4419.17, "executor_repair_llm_ms": 2620.59, "executor_repair_attempts": 2.0, "executor_repair_ms": 167.42} (Task: pg_002)
- **[Farm ID]** Parousia: 1 (Task: pg_003)
- **[KPI ID]** Producao: 104 (Task: pg_003)
- **[solved_sql]** task_sql::pg_003: question=Mostre a media de producao por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote, AVG(m.value) AS media_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'Producao'
  AND f.name = 'Parousia'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_003)
- **[stage_metrics]** task_metrics::pg_003: {"planner_ms": 3963.43, "sql_generator_ms": 4881.88, "executor_repair_ms": 123.71} (Task: pg_003)
- **[KPI ID]** Producao: 104 (Task: pg_004)
- **[Farm ID]** Parousia: 1 (Task: pg_004)
- **[solved_sql]** task_sql::pg_004: question=Mostre a producao mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS producao_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
ORDER BY l.id, m.date_record DESC; (Task: pg_004)
- **[stage_metrics]** task_metrics::pg_004: {"planner_ms": 3515.71, "sql_generator_ms": 4666.69, "executor_repair_ms": 111.41} (Task: pg_004)
- **[Farm ID]** Parousia: 1 (Task: pg_005)
- **[KPI ID]** Producao: 104 (Task: pg_005)
- **[solved_sql]** task_sql::pg_005: question=Mostre a produção total da fazenda Parousia em fevereiro de 2026. || sql=SELECT SUM(m.value) AS producao_total
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_005)
- **[stage_metrics]** task_metrics::pg_005: {"planner_ms": 3442.61, "sql_generator_ms": 2734.16, "executor_repair_ms": 119.11} (Task: pg_005)
- **[Farm ID]** Parousia: 1 (Task: pg_006)
- **[KPI ID]** consumo_medio: 106 (Task: pg_006)
- **[solved_sql]** task_sql::pg_006: question=Qual lote teve a maior media de consumo_medio na fazenda Parousia em fevereiro de 2026? || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_consumo_medio_fev
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'consumo_medio'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY media_consumo_medio_fev DESC
LIMIT 1; (Task: pg_006)
- **[stage_metrics]** task_metrics::pg_006: {"planner_ms": 4016.33, "sql_generator_ms": 5479.42, "executor_repair_ms": 113.78} (Task: pg_006)
- **[KPI ID]** Feed Cost: 118 (Task: pg_007)
- **[Farm ID]** Parousia: 1 (Task: pg_007)
- **[solved_sql]** task_sql::pg_007: question=Mostre a media de Feed Cost por lote na fazenda Parousia em janeiro de 2026. || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_feed_cost
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Cost'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_007)
- **[stage_metrics]** task_metrics::pg_007: {"planner_ms": 3933.65, "sql_generator_ms": 3005.82, "executor_repair_ms": 117.4} (Task: pg_007)
- **[Farm ID]** Parousia: 1 (Task: pg_008)
- **[Lote ID]** Lote D: 20 (Task: pg_008)
- **[solved_sql]** task_sql::pg_008: question=Mostre o DEL mais recente do lote D da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  m.value AS metric,
  m.date_record AS data
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'DEL'
  AND l.name = 'Lote D'
ORDER BY l.id, m.date_record DESC; (Task: pg_008)
- **[stage_metrics]** task_metrics::pg_008: {"planner_ms": 3531.64, "sql_generator_ms": 2739.84, "executor_repair_ms": 117.8} (Task: pg_008)
- **[KPI ID]** Feed Efficiency: 118 (Task: pg_009)
- **[Farm ID]** Parousia: 1 (Task: pg_009)
- **[solved_sql]** task_sql::pg_009: question=Mostre a media de Feed Efficiency por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_feed_efficiency
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Efficiency'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_009)
- **[stage_metrics]** task_metrics::pg_009: {"planner_ms": 3988.32, "sql_generator_ms": 4508.33, "executor_repair_ms": 121.03} (Task: pg_009)
- **[KPI ID]** Marmitas: 117 (Task: pg_010)
- **[Farm ID]** Parousia: 1 (Task: pg_010)
- **[Lote ID]** Lote C: 19 (Task: pg_010)
- **[solved_sql]** task_sql::pg_010: question=Mostre o total de Marmitas do lote C da fazenda Parousia em janeiro e fevereiro de 2026. || sql=SELECT SUM(m.value) AS total_marmitas
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote C'
  AND k.name_kpi = 'Marmitas'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'; (Task: pg_010)
- **[stage_metrics]** task_metrics::pg_010: {"planner_ms": 4026.52, "sql_generator_ms": 2878.95, "executor_repair_ms": 118.67} (Task: pg_010)
- **[KPI ID]** preco_leite: 106 (Task: pg_011)
- **[Farm ID]** Parousia: 1 (Task: pg_011)
- **[solved_sql]** task_sql::pg_011: question=Mostre o preco_leite mais recente de cada lote da fazenda Parousia. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS preco_leite_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'preco_leite'
ORDER BY l.id, m.date_record DESC; (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_011: {"planner_ms": 3551.1, "sql_generator_ms": 4927.31, "executor_repair_ms": 114.36} (Task: pg_011)
- **[KPI ID]** vaca_mastite: 107 (Task: pg_012)
- **[Farm ID]** Parousia: 1 (Task: pg_012)
- **[solved_sql]** task_sql::pg_012: question=Utilizando o valor mais recente por lote, mostre o total de vaca_mastite na fazenda Parousia. || sql=SELECT SUM(latest.value) AS total_vacas_mastite_mais_recente
FROM (
  SELECT DISTINCT ON (l.id)
         l.id,
         m.value
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  JOIN public.lote l ON l.id = m.lote_id
  WHERE f.name = 'Parousia'
    AND k.name_kpi = 'vaca_mastite'
  ORDER BY l.id, m.date_record DESC
) latest; (Task: pg_012)
- **[stage_metrics]** task_metrics::pg_012: {"planner_ms": 3576.32, "sql_generator_ms": 5073.38, "executor_repair_ms": 110.98} (Task: pg_012)
- **[KPI ID]** fat: 104 (Task: pg_013)
- **[KPI ID]** pro: 105 (Task: pg_013)
- **[Farm ID]** Parousia: 1 (Task: pg_013)
- **[solved_sql]** task_sql::pg_013: question=Mostre as medias de gordura (fat) e proteina (pro) por lote na fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote,
       AVG(CASE WHEN k.name_kpi = 'fat' THEN m.value END) AS media_gordura_fev,
       AVG(CASE WHEN k.name_kpi = 'pro' THEN m.value END) AS media_proteina_fev
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi IN ('fat', 'pro')
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_013: {"planner_ms": 4439.65, "sql_generator_ms": 5294.97, "executor_repair_ms": 123.22} (Task: pg_013)
- **[KPI ID]** Total Feed Cost: 104 (Task: pg_014)
- **[Farm ID]** Parousia: 1 (Task: pg_014)
- **[solved_sql]** task_sql::pg_014: question=Liste os 3 maiores valores de Total Feed Cost da fazenda Parousia em fevereiro de 2026. || sql=SELECT l.name AS lote,
       m.date_record AS data,
       m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Total Feed Cost'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
ORDER BY m.value DESC, m.date_record DESC
FETCH FIRST 3 ROWS ONLY; (Task: pg_014)
- **[stage_metrics]** task_metrics::pg_014: {"planner_ms": 3868.94, "sql_generator_ms": 5401.61, "executor_repair_ms": 106.68} (Task: pg_014)
- **[KPI ID]** Producao: 104 (Task: pg_015)
- **[Farm ID]** Parousia: 1 (Task: pg_015)
- **[Lote ID]** Lote A: 17 (Task: pg_015)
- **[Lote ID]** Lote B: 18 (Task: pg_015)
- **[solved_sql]** task_sql::pg_015: question=Qual a diferenca da producao total entre Lote A e Lote B na fazenda Parousia em fevereiro de 2026 (A menos B)? || sql=WITH prod AS (
  SELECT l.name AS lote, SUM(m.value) AS soma_producao
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  JOIN public.lote l ON l.id = m.lote_id
  WHERE f.name = 'Parousia'
    AND k.name_kpi = 'Producao'
    AND l.name IN ('Lote A', 'Lote B')
    AND m.date_record >= DATE '2026-02-01'
    AND m.date_record < DATE '2026-03-01'
  GROUP BY l.name
)
SELECT 
  (SELECT soma_producao FROM prod WHERE lote = 'Lote A') - 
  (SELECT soma_producao FROM prod WHERE lote = 'Lote B') AS diferenca_a_menos_b; (Task: pg_015)
- **[stage_metrics]** task_metrics::pg_015: {"planner_ms": 4529.86, "sql_generator_ms": 7590.44, "executor_repair_llm_ms": 3304.36, "executor_repair_attempts": 2.0, "executor_repair_ms": 6825.16} (Task: pg_015)
- **[KPI ID]** Producao: 104 (Task: pg_016)
- **[Farm ID]** Parousia: 1 (Task: pg_016)
- **[solved_sql]** task_sql::pg_016: question=Quantas medicoes de Producao existem por lote na fazenda Parousia? || sql=SELECT l.name AS lote,
       COUNT(m.id) AS quantidade_medicoes
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'Producao'
  AND f.name = 'Parousia'
GROUP BY l.name
ORDER BY l.name; (Task: pg_016)
- **[stage_metrics]** task_metrics::pg_016: {"planner_ms": 3479.99, "sql_generator_ms": 2465.63, "executor_repair_ms": 115.62} (Task: pg_016)
- **[KPI]** gordura: fat (Task: pg_017)
- **[KPI]** proteina: pro (Task: pg_017)
- **[KPI]** preco: preco_leite (Task: pg_017)
- **[solved_sql]** task_sql::pg_017: question=Mostre o valor mais recente dos atributos gordura, proteina e preco da tabela dado_complementar. || sql=SELECT DISTINCT ON (dc.atributo)
  dc.atributo,
  dc.value AS valor_mais_recente,
  dc.data_ref AS data_ref
FROM public.dado_complementar dc
WHERE dc.atributo IN ('gordura', 'proteina', 'preco')
ORDER BY dc.atributo, dc.data_ref DESC; (Task: pg_017)
- **[stage_metrics]** task_metrics::pg_017: {"planner_ms": 3057.92, "sql_generator_ms": 2447.92, "executor_repair_ms": 113.28} (Task: pg_017)
- **[Farm ID]** Parousia: 1 (Task: pg_018)
- **[KPI ID]** Producao: 104 (Task: pg_018)
- **[solved_sql]** task_sql::pg_018: question=Mostre a soma mensal de Producao da fazenda Parousia. || sql=SELECT DATE_TRUNC('month', m.date_record)::date AS mes,
       SUM(m.value) AS soma_producao
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN farm f ON f.id = m.farm_id
WHERE k.name_kpi = 'Producao'
  AND f.name = 'Parousia'
GROUP BY mes
ORDER BY mes; (Task: pg_018)
- **[stage_metrics]** task_metrics::pg_018: {"planner_ms": 3512.75, "sql_generator_ms": 2573.82, "executor_repair_ms": 115.18} (Task: pg_018)
- **[KPI ID]** Producao: 104 (Task: pg_019)
- **[solved_sql]** task_sql::pg_019: question=Pela view mensal, mostre a soma de Producao por lote em fevereiro de 2026. || sql=SELECT l.name AS lote,
       DATE_TRUNC('month', m.date_record)::date AS mes,
       SUM(m.value) AS soma_producao
FROM measure m
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name, mes
ORDER BY mes; (Task: pg_019)
- **[stage_metrics]** task_metrics::pg_019: {"planner_ms": 3761.47, "sql_generator_ms": 4731.04, "executor_repair_ms": 121.93} (Task: pg_019)
- **[KPI ID]** Producao: 104 (Task: pg_020)
- **[Farm ID]** Parousia: 1 (Task: pg_020)
- **[solved_sql]** task_sql::pg_020: question=Pela view enriquecida, mostre a media de quality_score de Producao por lote na fazenda Parousia entre janeiro e fevereiro de 2026. || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_quality_score_producao
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_020)
- **[stage_metrics]** task_metrics::pg_020: {"planner_ms": 4595.84, "sql_generator_ms": 5110.09, "executor_repair_ms": 102.2} (Task: pg_020)
- **[Lote ID]** Lote A: 17 (Task: pg_001)
- **[solved_sql]** task_sql::pg_001: question=Mostre os valores diários de volume produzido no Lote A entre 1 e 7 de janeiro de 2026. || sql=SELECT l.name AS lote, m.date_record, SUM(m.value) AS volume_produzido
FROM measure m
JOIN lote l ON l.id = m.lote_id
WHERE l.name = 'Lote A'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-01-08'
GROUP BY l.name, m.date_record
ORDER BY m.date_record; (Task: pg_001)
- **[stage_metrics]** task_metrics::pg_001: {"planner_ms": 3474.93, "sql_generator_ms": 4230.72, "executor_repair_ms": 116.26} (Task: pg_001)
- **[Lote ID]** Lote B: 18 (Task: pg_002)
- **[solved_sql]** task_sql::pg_002: question=Mostre os valores diários de volume produzido no Lote B entre 1 e 7 de janeiro de 2026. || sql=SELECT m.date_record,
       SUM(m.value) AS volume_produzido
FROM measure m
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE l.name = 'Lote B'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-01-08'
GROUP BY m.date_record
ORDER BY m.date_record; (Task: pg_002)
- **[stage_metrics]** task_metrics::pg_002: {"planner_ms": 3506.98, "sql_generator_ms": 2733.0, "executor_repair_ms": 115.86} (Task: pg_002)
- **[Lote ID]** Lote C: 19 (Task: pg_003)
- **[solved_sql]** task_sql::pg_003: question=Mostre os valores diários de ingestão no Lote C entre 1 e 7 de fevereiro de 2026. || sql=SELECT l.name AS lote,
       m.date_record,
       SUM(m.value) AS ingestao_diaria
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
WHERE l.name = 'Lote C'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-02-08'
GROUP BY l.name, m.date_record
ORDER BY m.date_record; (Task: pg_003)
- **[stage_metrics]** task_metrics::pg_003: {"planner_ms": 3571.6, "sql_generator_ms": 4350.26, "executor_repair_ms": 122.86} (Task: pg_003)
- **[Lote ID]** Lote E: 19 (Task: pg_004)
- **[solved_sql]** task_sql::pg_004: question=Mostre os valores diários de ingestão no Lote E entre 1 e 7 de fevereiro de 2026. || sql=SELECT l.name AS lote,
       m.date_record,
       SUM(m.value) AS ingestao_diaria
FROM measure m
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE l.name = 'Lote E'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-02-08'
GROUP BY l.name, m.date_record
ORDER BY l.name, m.date_record; (Task: pg_004)
- **[stage_metrics]** task_metrics::pg_004: {"planner_ms": 3403.26, "sql_generator_ms": 2799.19, "executor_repair_ms": 116.52} (Task: pg_004)
- **[Lote ID]** Lote A: 17 (Task: pg_005)
- **[KPI ID]** Producao: 104 (Task: pg_005)
- **[solved_sql]** task_sql::pg_005: question=Qual foi a média de volume produzido no Lote A em fevereiro de 2026? || sql=SELECT l.name AS lote, AVG(m.value) AS media_volume_produzido
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
WHERE l.name = 'Lote A'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name; (Task: pg_005)
- **[stage_metrics]** task_metrics::pg_005: {"planner_ms": 3393.65, "sql_generator_ms": 4029.95, "executor_repair_ms": 121.35} (Task: pg_005)
- **[Lote ID]** Lote B: 18 (Task: pg_006)
- **[solved_sql]** task_sql::pg_006: question=Qual foi a média de volume produzido no Lote B em fevereiro de 2026? || sql=SELECT l.name AS lote,
       AVG(m.value) AS media_volume_produzido
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
WHERE l.name = 'Lote B'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name; (Task: pg_006)
- **[stage_metrics]** task_metrics::pg_006: {"planner_ms": 3538.26, "sql_generator_ms": 4135.55, "executor_repair_ms": 112.32} (Task: pg_006)
- **[Lote ID]** Lote A: 17 (Task: pg_007)
- **[solved_sql]** task_sql::pg_007: question=Qual foi o total de volume produzido no Lote A em fevereiro de 2026? || sql=SELECT SUM(m.value) AS total_volume
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
WHERE l.name = 'Lote A'
AND m.date_record >= DATE '2026-02-01'
AND m.date_record < DATE '2026-03-01'; (Task: pg_007)
- **[stage_metrics]** task_metrics::pg_007: {"planner_ms": 3486.16, "sql_generator_ms": 3915.77, "executor_repair_llm_ms": 2820.0, "executor_repair_attempts": 4.0, "executor_repair_ms": 184.56} (Task: pg_007)
- **[Lote ID]** Lote C: 19 (Task: pg_008)
- **[solved_sql]** task_sql::pg_008: question=Qual foi o total de ingestão no Lote C em fevereiro de 2026? || sql=SELECT SUM(m.value) AS total_ingestao
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
WHERE l.name = 'Lote C'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_008)
- **[stage_metrics]** task_metrics::pg_008: {"planner_ms": 3681.11, "sql_generator_ms": 4026.45, "executor_repair_ms": 177.64} (Task: pg_008)
- **[Lote ID]** Lote E: 19 (Task: pg_009)
- **[solved_sql]** task_sql::pg_009: question=Qual foi o maior valor de faturamento com leite no Lote E em fevereiro de 2026? || sql=SELECT l.name AS lote, m.date_record AS data, m.value AS valor
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE l.name = 'Lote E'
  AND k.name_kpi = 'faturamento'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_009)
- **[stage_metrics]** task_metrics::pg_009: {"planner_ms": 3681.14, "sql_generator_ms": 4557.27, "executor_repair_llm_ms": 2713.8, "executor_repair_attempts": 4.0, "executor_repair_ms": 11079.08, "executor_empty_accepted": 1.0} (Task: pg_009)
- **[Lote ID]** Lote E: 19 (Task: pg_010)
- **[solved_sql]** task_sql::pg_010: question=Qual foi o menor valor de faturamento com leite no Lote E em fevereiro de 2026? || sql=SELECT MIN(m.value) AS menor_valor_faturamento
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE l.name = 'Lote E'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_010)
- **[stage_metrics]** task_metrics::pg_010: {"planner_ms": 3502.59, "sql_generator_ms": 5209.72, "executor_repair_llm_ms": 2551.9, "executor_repair_attempts": 4.0, "executor_repair_ms": 162.35} (Task: pg_010)
- **[Lote ID]** Lote A: 17 (Task: pg_011)
- **[solved_sql]** task_sql::pg_011: question=Quantos registros de volume produzido existem no Lote A em fevereiro de 2026? || sql=SELECT COUNT(m.id) AS count
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE l.name = 'Lote A'
  AND k.name_kpi = 'volume_produzido'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_011)
- **[stage_metrics]** task_metrics::pg_011: {"planner_ms": 3675.04, "sql_generator_ms": 2750.6, "executor_repair_ms": 108.62} (Task: pg_011)
- **[Lote ID]** Lote C: 19 (Task: pg_012)
- **[solved_sql]** task_sql::pg_012: question=Quantos registros de ingestão existem no Lote C em fevereiro de 2026? || sql=SELECT COUNT(*) AS count_records
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
WHERE l.name = 'Lote C'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'; (Task: pg_012)
- **[stage_metrics]** task_metrics::pg_012: {"planner_ms": 3341.38, "sql_generator_ms": 2479.96, "executor_repair_ms": 104.08} (Task: pg_012)
- **[Lote ID]** Lote C: 19 (Task: pg_013)
- **[Lote ID]** Lote A: 17 (Task: pg_013)
- **[Lote ID]** Lote E: 19 (Task: pg_013)
- **[solved_sql]** task_sql::pg_013: question=Qual foi a média de ingestão por lote em fevereiro de 2026? || sql=SELECT l.name AS lote, AVG(m.value) AS media_ingestao
FROM measure m
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'ingestion'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name; (Task: pg_013)
- **[stage_metrics]** task_metrics::pg_013: {"planner_ms": 3760.52, "sql_generator_ms": 4885.34, "executor_repair_llm_ms": 2571.48, "executor_repair_attempts": 4.0, "executor_repair_ms": 10606.52, "executor_empty_accepted": 1.0} (Task: pg_013)
- **[KPI ID]** volume_produzido: 117 (Task: pg_014)
- **[Lote ID]** Lote A: 17 (Task: pg_014)
- **[Lote ID]** Lote B: 18 (Task: pg_014)
- **[Lote ID]** Lote C: 19 (Task: pg_014)
- **[solved_sql]** task_sql::pg_014: question=Qual foi o total de volume produzido por lote em fevereiro de 2026? || sql=SELECT l.name AS lote, SUM(m.value) AS total_volume
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
WHERE m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY total_volume DESC; (Task: pg_014)
- **[stage_metrics]** task_metrics::pg_014: {"planner_ms": 3512.22, "sql_generator_ms": 5095.33, "executor_repair_llm_ms": 3339.09, "executor_repair_attempts": 4.0, "executor_repair_ms": 115.23} (Task: pg_014)
- **[KPI ID]** volume_produzido: 117 (Task: pg_015)
- **[Lote ID]** Lote C: 19 (Task: pg_015)
- **[Lote ID]** Lote B: 18 (Task: pg_015)
- **[Lote ID]** Lote A: 17 (Task: pg_015)
- **[solved_sql]** task_sql::pg_015: question=Qual foi o valor mais recente de volume produzido de cada lote? || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS volume_produzido,
  m.date_record AS data
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'Volume'
ORDER BY l.id, m.date_record DESC; (Task: pg_015)
- **[stage_metrics]** task_metrics::pg_015: {"planner_ms": 3525.01, "sql_generator_ms": 2583.0, "executor_repair_llm_ms": 2629.8, "executor_repair_attempts": 4.0, "executor_repair_ms": 10876.65, "executor_empty_accepted": 1.0} (Task: pg_015)
- **[KPI ID]** ingestion: 105 (Task: pg_016)
- **[Lote ID]** Lote A: 17 (Task: pg_016)
- **[Lote ID]** Lote B: 18 (Task: pg_016)
- **[Lote ID]** Lote C: 19 (Task: pg_016)
- **[solved_sql]** task_sql::pg_016: question=Qual foi o valor mais recente de ingestão de cada lote? || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS valor,
  m.date_record AS data
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
ORDER BY l.id, m.date_record DESC; (Task: pg_016)
- **[stage_metrics]** task_metrics::pg_016: {"planner_ms": 2842.47, "sql_generator_ms": 3698.87, "executor_repair_ms": 116.76} (Task: pg_016)
- **[Lote ID]** Lote A: 17 (Task: pg_017)
- **[Lote ID]** Lote B: 18 (Task: pg_017)
- **[Lote ID]** Lote C: 19 (Task: pg_017)
- **[solved_sql]** task_sql::pg_017: question=Mostre os valores mais recentes de venda do litro por lote. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS valor,
  m.date_record AS data
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'venda do litro'
ORDER BY l.id, m.date_record DESC; (Task: pg_017)
- **[stage_metrics]** task_metrics::pg_017: {"planner_ms": 2944.94, "sql_generator_ms": 4402.29, "executor_repair_llm_ms": 2740.88, "executor_repair_attempts": 4.0, "executor_repair_ms": 11797.87, "executor_empty_accepted": 1.0} (Task: pg_017)
- **[KPI]** faturamento: Desperdicio Faturamento (Task: pg_018)
- **[Lote ID]** Lote A: 17 (Task: pg_018)
- **[Lote ID]** Lote B: 18 (Task: pg_018)
- **[Lote ID]** Lote C: 19 (Task: pg_018)
- **[solved_sql]** task_sql::pg_018: question=Mostre os valores mais recentes de faturamento com leite por lote. || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS faturamento_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'Faturamento com leite'
ORDER BY l.id, m.date_record DESC; (Task: pg_018)
- **[stage_metrics]** task_metrics::pg_018: {"planner_ms": 3122.76, "sql_generator_ms": 3979.63, "executor_repair_llm_ms": 2488.97, "executor_repair_attempts": 4.0, "executor_repair_ms": 10226.63, "executor_empty_accepted": 1.0} (Task: pg_018)
- **[stage_metrics]** task_metrics::pg_019: {"planner_ms": 3174.59, "sql_generator_ms": 5957.99, "executor_repair_llm_ms": 3030.58, "executor_repair_attempts": 4.0, "executor_repair_ms": 54.82} (Task: pg_019)
- **[KPI ID]** ingestion: 105 (Task: pg_020)
- **[solved_sql]** task_sql::pg_020: question=Quais lotes têm valor mais recente de ingestão maior que 30? || sql=SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS valor,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE k.name_kpi = 'ingest'
ORDER BY l.id, m.date_record DESC; (Task: pg_020)
- **[stage_metrics]** task_metrics::pg_020: {"planner_ms": 3035.76, "sql_generator_ms": 5087.45, "executor_repair_llm_ms": 3021.49, "executor_repair_attempts": 4.0, "executor_repair_ms": 12768.67, "executor_empty_accepted": 1.0} (Task: pg_020)
- **[solved_sql]** task_sql::pg_021: question=Quantos registros existem para cada indicador complementar? || sql=SELECT k.name_kpi, l.name, COUNT(m.id) AS count_records
FROM public.measure m
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
GROUP BY k.name_kpi, l.name
ORDER BY k.name_kpi, l.name; (Task: pg_021)
- **[stage_metrics]** task_metrics::pg_021: {"planner_ms": 3051.41, "sql_generator_ms": 4050.25, "executor_repair_ms": 115.2} (Task: pg_021)
- **[KPI ID]** fat: 104 (Task: pg_022)
- **[KPI ID]** pro: 105 (Task: pg_022)
- **[KPI ID]** preco_leite: 106 (Task: pg_022)
- **[solved_sql]** task_sql::pg_022: question=Qual é a média de valor de cada indicador complementar? || sql=SELECT k.name_kpi, AVG(m.value) AS media_valor
FROM public.measure m
JOIN public.kpi k ON k.id = m.id_kpi_mea
GROUP BY k.name_kpi
ORDER BY k.name_kpi; (Task: pg_022)
- **[stage_metrics]** task_metrics::pg_022: {"planner_ms": 3194.15, "sql_generator_ms": 3307.14, "executor_repair_ms": 115.58} (Task: pg_022)
- **[lote_id]** Lote A: 17 (Task: pg_023)
- **[lote_id]** Lote B: 18 (Task: pg_023)
- **[lote_id]** Lote C: 19 (Task: pg_023)
- **[solved_sql]** task_sql::pg_023: question=Qual é o maior valor já registrado para cada indicador complementar? || sql=WITH recent_measures AS (
    SELECT 
        m.lote_id,
        m.value AS feed_efficiency_mais_recente,
        m.date_record AS data_registro,
        ROW_NUMBER() OVER (PARTITION BY m.lote_id ORDER BY m.date_record DESC) as rn
    FROM public.measure m
    JOIN public.farm f ON f.id = m.farm_id
    JOIN public.kpi k ON k.id = m.id_kpi_mea
    WHERE f.name = 'Aroeira'
      AND k.name_kpi = 'Feed Efficiency'
)
SELECT 
    l.name AS lote,
    rm.feed_efficiency_mais_recente,
    rm.data_registro
FROM recent_measures rm
JOIN public.lote l ON l.id = rm.lote_id
WHERE rm.rn = 1
ORDER BY l.name, rm.data_registro DESC; (Task: pg_023)
- **[stage_metrics]** task_metrics::pg_023: {"planner_ms": 3184.09, "sql_generator_ms": 2527.28, "executor_repair_llm_ms": 3118.43, "executor_repair_attempts": 2.0, "executor_repair_ms": 6531.02, "executor_empty_accepted": 1.0} (Task: pg_023)
- **[KPI ID]** fat: 104 (Task: pg_024)
- **[KPI ID]** pro: 105 (Task: pg_024)
- **[KPI ID]** preco_leite: 106 (Task: pg_024)
- **[solved_sql]** task_sql::pg_024: question=Qual é o menor valor já registrado para cada indicador complementar? || sql=SELECT l.name AS lote,
       m.value AS del_mais_recente,
       m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Aroeira'
  AND k.name_kpi = 'DEL'
ORDER BY l.id, m.date_record DESC; (Task: pg_024)
- **[stage_metrics]** task_metrics::pg_024: {"planner_ms": 3143.76, "sql_generator_ms": 4604.09, "executor_repair_llm_ms": 2652.69, "executor_repair_attempts": 2.0, "executor_repair_ms": 5363.67, "executor_empty_accepted": 1.0} (Task: pg_024)
- **[solved_sql]** task_sql::pg_025: question=Mostre os valores dos indicadores complementares na data mais recente do histórico. || sql=SELECT DISTINCT ON (k.name_kpi)
  k.name_kpi AS indicador_complementar,
  m.value,
  m.date_record
FROM public.measure m
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi IN ('Indicador Complementar 1', 'Indicador Complementar 2')
ORDER BY k.name_kpi, m.date_record DESC; (Task: pg_025)
- **[stage_metrics]** task_metrics::pg_025: {"planner_ms": 2995.48, "sql_generator_ms": 6305.15, "executor_repair_llm_ms": 2625.99, "executor_repair_attempts": 4.0, "executor_repair_ms": 10512.0, "executor_empty_accepted": 1.0} (Task: pg_025)
- **[stage_metrics]** task_metrics::pg_026: {"planner_ms": 3186.37, "sql_generator_ms": 3955.51, "executor_repair_ms": 52.85} (Task: pg_026)
- **[lote_id]** Lote A: 17 (Task: pg_027)
- **[lote_id]** Lote B: 18 (Task: pg_027)
- **[lote_id]** Lote C: 19 (Task: pg_027)
- **[solved_sql]** task_sql::pg_027: question=Quais são os 5 maiores valores já registrados no histórico complementar? || sql=WITH ranked_values AS (
    SELECT l.name AS lote,
           m.date_record AS data,
           m.value AS valor,
           ROW_NUMBER() OVER (ORDER BY m.value DESC) as rn
    FROM public.measure m
    JOIN public.farm f ON f.id = m.farm_id
    JOIN public.kpi k ON k.id = m.id_kpi_mea
    JOIN public.lote l ON l.id = m.lote_id
    WHERE f.name = 'Aroeira'
      AND k.name_kpi = 'Total Feed Cost'
      AND m.date_record >= DATE '2026-02-01'
      AND m.date_record < DATE '2026-03-01'
)
SELECT lote, data, valor
FROM ranked_values
WHERE rn <= 5; (Task: pg_027)
- **[stage_metrics]** task_metrics::pg_027: {"planner_ms": 2087.1, "sql_generator_ms": 3019.91, "executor_repair_llm_ms": 3087.95, "executor_repair_attempts": 2.0, "executor_repair_ms": 6290.09, "executor_empty_accepted": 1.0} (Task: pg_027)
- **[stage_metrics]** task_metrics::pg_028: {"planner_ms": 2090.85, "sql_generator_ms": 3216.11, "executor_repair_llm_ms": 2893.24, "executor_repair_attempts": 2.0, "executor_repair_ms": 61.56} (Task: pg_028)
- **[stage_metrics]** task_metrics::pg_029: {"planner_ms": 4045.11, "sql_generator_ms": 6024.07, "executor_repair_ms": 64.4, "executor_repair_llm_ms": 2717.96, "executor_repair_attempts": 4.0} (Task: pg_029)
- **[stage_metrics]** task_metrics::pg_030: {"planner_ms": 4022.91, "sql_generator_ms": 4610.29, "executor_repair_ms": 57.03} (Task: pg_030)
