SELECT l.name AS lote, AVG(m.value) AS valor_medio
FROM measure m
JOIN lote l ON m.lote_id = l.id
GROUP BY l.name
HAVING AVG(m.value) > 100
ORDER BY valor_medio DESC;