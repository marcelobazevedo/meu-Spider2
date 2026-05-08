SELECT l.name AS lote, m.value AS valor, m.date_record AS data
FROM measure m
JOIN lote l ON m.lote_id = l.id
ORDER BY m.value DESC
LIMIT 1;