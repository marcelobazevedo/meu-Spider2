SELECT DISTINCT ON (l.id) 
    l.name AS lote,
    m.date_record AS data_primeiro_registro
FROM 
    measure m
JOIN 
    lote l ON m.lote_id = l.id
ORDER BY 
    l.id, m.date_record ASC;