SELECT 
  l.name AS lote,
  COUNT(m.id) AS quantidade_registros
FROM measure m
JOIN lote l ON l.id = m.lote_id
GROUP BY l.name
ORDER BY quantidade_registros DESC;