SELECT m.date_record,
       SUM(m.value) AS volume_produzido
FROM measure m
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE l.name = 'Lote B'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-01-08'
GROUP BY m.date_record
ORDER BY m.date_record;