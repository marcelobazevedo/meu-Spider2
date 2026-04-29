SELECT
  m.date_record AS data,
  f.name AS fazenda,
  l.name AS lote,
  m.value AS valor
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Total Feed Cost'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
ORDER BY m.value DESC
LIMIT 3;