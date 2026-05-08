SELECT l.name AS lote, AVG(m.value) AS media_valor
FROM measure m
JOIN lote l ON m.lote_id = l.id
GROUP BY l.name
ORDER BY media_valor DESC
LIMIT 1;