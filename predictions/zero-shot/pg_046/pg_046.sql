SELECT 
    l.id AS lote_id,
    l.name AS lote_nome,
    m.date_record AS data_registro,
    m.value AS valor
FROM 
    measure m
JOIN 
    lote l ON m.lote_id = l.id
ORDER BY 
    m.date_record DESC
LIMIT 10;