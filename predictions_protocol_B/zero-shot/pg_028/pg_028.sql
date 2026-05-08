SELECT 
    l.id AS lote_id, 
    COUNT(m.id) AS registro_count
FROM 
    lote l
LEFT JOIN 
    measure m ON l.id = m.lote_id
GROUP BY 
    l.id;