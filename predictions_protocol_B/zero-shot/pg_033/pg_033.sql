SELECT 
    l.id AS lote_id,
    COUNT(DISTINCT m.date_record) AS numero_dias_registros
FROM 
    measure m
JOIN 
    lote l ON m.lote_id = l.id
WHERE 
    f.name = 'Parousia'
GROUP BY 
    l.id;