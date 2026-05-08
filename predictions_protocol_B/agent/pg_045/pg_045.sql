SELECT l.name AS lote, MAX(m.date_record) AS data
FROM measure m
JOIN lote l ON l.id = m.lote_id
GROUP BY l.name
ORDER BY l.name;