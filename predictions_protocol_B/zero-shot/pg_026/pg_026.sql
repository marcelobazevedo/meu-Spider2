SELECT l.id AS lote, MAX(m.value) AS valor
FROM measure m
JOIN lote l ON m.lote_id = l.id
GROUP BY l.id
ORDER BY valor DESC
LIMIT 1;