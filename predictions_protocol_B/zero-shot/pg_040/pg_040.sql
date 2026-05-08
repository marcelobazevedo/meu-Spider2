SELECT 
    l.id AS lote_id,
    MAX(m.value) AS max_value,
    MIN(m.value) AS min_value
FROM 
    measure m
JOIN 
    lote l ON m.lote_id = l.id
GROUP BY 
    l.id;