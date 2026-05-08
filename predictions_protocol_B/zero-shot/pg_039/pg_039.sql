SELECT m.date_record::date AS dia, COUNT(*) AS quantidade_registros
FROM measure m
JOIN lote l ON m.lote_id = l.id
GROUP BY m.date_record::date
ORDER BY quantidade_registros ASC, m.date_record::date ASC
LIMIT 1;