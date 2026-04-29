WITH producao_lotes AS (
  SELECT 
    l.name AS lote, 
    SUM(m.value) AS total_producao
  FROM measure m
  JOIN farm f ON f.id = m.farm_id
  JOIN lote l ON l.id = m.lote_id
  JOIN kpi k ON k.id = m.id_kpi_mea
  WHERE f.name = 'Parousia'
    AND k.name_kpi = 'Producao'
    AND m.date_record >= DATE '2026-02-01'
    AND m.date_record < DATE '2026-03-01'
  GROUP BY l.name
)
SELECT 
  (SELECT total_producao FROM producao_lotes WHERE lote = 'Lote A') -
  (SELECT total_producao FROM producao_lotes WHERE lote = 'Lote B') AS diferenca_producao;