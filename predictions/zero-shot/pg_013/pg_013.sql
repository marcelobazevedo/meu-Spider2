SELECT m.date_record::date AS dia, COUNT(*) AS quantidade_registros
FROM measure m
GROUP BY m.date_record::date
ORDER BY quantidade_registros DESC
LIMIT 1;