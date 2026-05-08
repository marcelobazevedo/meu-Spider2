SELECT 
    l.id AS lote_id,
    COUNT(m.id) AS quantidade_registros
FROM 
    lote l
LEFT JOIN 
    measure m ON l.id = m.lote_id
GROUP BY 
    l.id
ORDER BY 
    l.id;