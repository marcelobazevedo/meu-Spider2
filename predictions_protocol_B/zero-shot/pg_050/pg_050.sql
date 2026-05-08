SELECT 
    l.id AS lote_id, 
    COUNT(m.id) AS total_registros
FROM 
    measure m
JOIN 
    lote l ON m.lote_id = l.id
WHERE 
    DATE_TRUNC('year', m.date_record) = '2026-01-01'::date
GROUP BY 
    l.id;