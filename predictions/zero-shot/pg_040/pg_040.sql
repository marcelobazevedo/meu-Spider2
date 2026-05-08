SELECT 
    l.id AS lote,
    MAX(m.value) AS valor_maximo,
    MIN(m.value) AS valor_minimo
FROM 
    measure m
JOIN 
    lote l ON m.lote_id = l.id
GROUP BY 
    l.id
ORDER BY 
    l.id;