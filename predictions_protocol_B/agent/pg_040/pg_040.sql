SELECT
  l.name AS lote,
  MAX(m.value) AS max_value,
  MIN(m.value) AS min_value
FROM measure m
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'IoFC / litro'
GROUP BY l.name
ORDER BY l.name;