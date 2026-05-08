SELECT DISTINCT ON (m.lote_id) 
    l.id AS lote, 
    m.date_record AS data, 
    m.value AS valor
FROM 
    measure m
JOIN 
    lote l ON m.lote_id = l.id
ORDER BY 
    m.lote_id, m.date_record DESC;