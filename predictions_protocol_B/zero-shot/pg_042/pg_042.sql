SELECT l.id AS lote, AVG(m.value) AS media_valor
FROM measure m
JOIN lote l ON m.lote_id = l.id
WHERE f.name = 'Parousia'
GROUP BY l.id
HAVING AVG(m.value) > 100;