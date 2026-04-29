SELECT
  l.name AS lote,
  m.date_record AS data,
  m.value AS valor
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'consumo_medio'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name, m.date_record, m.value
ORDER BY AVG(m.value) DESC, m.date_record DESC
LIMIT 1;