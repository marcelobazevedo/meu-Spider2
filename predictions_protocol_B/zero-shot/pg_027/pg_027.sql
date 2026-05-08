SELECT l.id AS lote, MIN(m.value) AS valor_minimo
FROM measure m
JOIN lote l ON m.lote_id = l.id
GROUP BY l.id
ORDER BY valor_minimo ASC
LIMIT 1;