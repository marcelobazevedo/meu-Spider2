SELECT DISTINCT ON (l.id) 
    l.name AS lote, 
    m.value AS valor, 
    m.date_record AS data
FROM 
    measure m
JOIN 
    lote l ON m.lote_id = l.id
ORDER BY 
    l.id, 
    m.date_record DESC;