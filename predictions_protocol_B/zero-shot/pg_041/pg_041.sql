SELECT l.id, l.name, COUNT(m.id) AS record_count
FROM lote l
JOIN measure m ON l.id = m.lote_id
WHERE f.name = 'Parousia'
GROUP BY l.id, l.name
HAVING COUNT(m.id) > 50;