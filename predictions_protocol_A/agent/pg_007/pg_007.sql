SELECT
  l.name AS lote,
  AVG(m.value) AS custo_medio
FROM measure m
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'Feed Cost'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01'
GROUP BY l.name
ORDER BY l.name;