SELECT l.name AS lote,
       m.date_record,
       SUM(m.value) AS ingestao_diaria
FROM measure m
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE l.name = 'Lote E'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-02-08'
GROUP BY l.name, m.date_record
ORDER BY l.name, m.date_record;