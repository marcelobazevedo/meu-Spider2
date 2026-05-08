SELECT m.date_record AS dia, COUNT(*) AS numero_registros
FROM measure m
JOIN lote l ON m.lote_id = l.id
WHERE f.name = 'Parousia'
GROUP BY m.date_record
ORDER BY numero_registros DESC
LIMIT 1;