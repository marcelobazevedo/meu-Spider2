SELECT 
  l.name AS lote,
  COUNT(m.id) AS count_records
FROM measure m
JOIN lote l ON l.id = m.lote_id
GROUP BY l.name
HAVING COUNT(m.id) > 50
ORDER BY l.name;