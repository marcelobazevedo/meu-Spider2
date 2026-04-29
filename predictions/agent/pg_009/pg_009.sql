SELECT
  l.name AS lote,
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
ORDER BY 2 DESC;