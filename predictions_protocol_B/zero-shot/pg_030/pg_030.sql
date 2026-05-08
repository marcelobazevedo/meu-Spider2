SELECT l.name AS lote, m.date_record AS data, m.value AS valor
FROM measure m
JOIN lote l ON m.lote_id = l.id
ORDER BY m.value DESC, m.date_record DESC
LIMIT 5;