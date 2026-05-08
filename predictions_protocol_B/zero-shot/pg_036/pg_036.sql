SELECT 
    l.id AS lote_id, 
    SUM(m.value) AS total_value
FROM 
    measure m
JOIN 
    lote l ON m.lote_id = l.id
GROUP BY 
    l.id;