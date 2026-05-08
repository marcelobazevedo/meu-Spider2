SELECT 
    l.id AS lote,
    COUNT(DISTINCT m.date_record) AS dias_com_registro
FROM 
    measure m
JOIN 
    lote l ON m.lote_id = l.id
GROUP BY 
    l.id
ORDER BY 
    l.id;