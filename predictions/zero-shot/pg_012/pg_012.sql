SELECT COUNT(*) AS total_records
FROM measure m
JOIN lote l ON m.lote_id = l.id
WHERE l.name = 'C'
AND DATE_TRUNC('month', m.date_record) >= '2026-02-01'::date
AND DATE_TRUNC('month', m.date_record) < '2026-03-01'::date;