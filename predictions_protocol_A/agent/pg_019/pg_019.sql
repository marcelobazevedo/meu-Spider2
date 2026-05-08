SELECT
  l.name AS lote,
  SUM(m.value) AS total_economic_result
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'IoFC'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'
GROUP BY l.name
ORDER BY total_economic_result DESC
LIMIT 1;