SELECT 
    l.id AS lote_id,
    COUNT(*) AS total_registros
FROM 
    measure m
JOIN 
    lote l ON m.lote_id = l.id
WHERE 
    m.date_record >= '2026-01-01'::date
    AND m.date_record < '2027-01-01'::date
GROUP BY 
    l.id
ORDER BY 
    l.id;