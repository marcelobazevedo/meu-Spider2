SELECT l.id AS lote_id, COUNT(m.id) AS registro_count
FROM measure m
JOIN lote l ON m.lote_id = l.id
GROUP BY l.id
HAVING COUNT(m.id) > 50
ORDER BY l.id;