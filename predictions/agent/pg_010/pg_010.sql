SELECT
  SUM(m.value) AS total_marmitas
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote C'
  AND k.name_kpi = 'Marmitas'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-03-01';