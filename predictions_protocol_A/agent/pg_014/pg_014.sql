SELECT
  l.name AS lote,
  m.date_record AS data,
  SUM(m.value) AS valor
FROM measure m
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'Total Feed Cost'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name, m.date_record
ORDER BY valor DESC
LIMIT 3;