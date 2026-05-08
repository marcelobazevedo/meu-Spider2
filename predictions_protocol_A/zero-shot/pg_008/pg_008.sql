SELECT DISTINCT ON (m.lote_id) 
    m.date_record AS dia_em_lactacao, 
    l.name AS lote
FROM 
    measure m
JOIN 
    lote l ON m.lote_id = l.id
WHERE 
    l.name = 'D' AND f.name = 'Parousia'
ORDER BY 
    m.lote_id, m.date_record DESC;