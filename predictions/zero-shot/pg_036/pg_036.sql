SELECT 
    l.id AS lote,
    SUM(m.value) AS soma_total
FROM 
    measure m
JOIN 
    lote l ON m.lote_id = l.id
GROUP BY 
    l.id
ORDER BY 
    l.id;