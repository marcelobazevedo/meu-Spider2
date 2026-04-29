SELECT DISTINCT ON (l.id) 
    l.name AS lote, 
    m.date_record AS data, 
    m.value AS preco_leite
FROM 
    measure m
JOIN 
    kpi k ON k.id = m.id_kpi_mea
JOIN 
    lote l ON l.id = m.lote_id
JOIN 
    farm f ON f.id = m.farm_id
WHERE 
    k.name_kpi = 'preco_leite' 
    AND f.name = 'Parousia'
ORDER BY 
    l.id, m.date_record DESC;