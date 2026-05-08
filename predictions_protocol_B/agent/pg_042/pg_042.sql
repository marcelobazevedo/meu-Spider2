SELECT
  l.name AS lote,
  AVG(m.value) AS valor_medio
FROM measure m
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'IoFC / litro'
GROUP BY l.name
HAVING AVG(m.value) > 100
ORDER BY l.name;