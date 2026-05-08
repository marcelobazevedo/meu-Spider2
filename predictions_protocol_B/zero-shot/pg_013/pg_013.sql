SELECT m.date_record AS dia, COUNT(*) AS numero_registros
FROM measure m
GROUP BY m.date_record
ORDER BY numero_registros DESC
LIMIT 1;