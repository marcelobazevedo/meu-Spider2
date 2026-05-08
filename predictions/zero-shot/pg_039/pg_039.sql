SELECT m.date_record AS dia, COUNT(*) AS numero_registros
FROM measure m
JOIN lote l ON m.lote_id = l.id
GROUP BY m.date_record
ORDER BY numero_registros ASC
LIMIT 1;