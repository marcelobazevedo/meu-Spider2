SELECT l.id AS lote, AVG(m.value) AS media_valor
FROM measure m
JOIN lote l ON m.lote_id = l.id
GROUP BY l.id
ORDER BY media_valor DESC
LIMIT 1;