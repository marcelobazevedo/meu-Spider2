SELECT
  l.name AS lote,
  AVG(m.value) AS media_valor
FROM measure m
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'IoFC / litro'
GROUP BY l.name
ORDER BY media_valor DESC
LIMIT 1;