SELECT 
    l.name AS lote,
    m.date_record AS data,
    m.value AS valor
FROM 
    measure m
JOIN 
    lote l ON m.lote_id = l.id
ORDER BY 
    m.value ASC, m.date_record ASC
LIMIT 5;