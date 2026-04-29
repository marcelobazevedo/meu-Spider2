SELECT 
    m.date_record AS data,
    m.value AS valor
FROM 
    measure m
JOIN 
    kpi k ON k.id = m.id_kpi_mea
JOIN 
    lote l ON l.id = m.lote_id
JOIN 
    farm f ON f.id = m.farm_id
WHERE 
    k.name_kpi = 'DEL'
    AND l.name = 'D'
    AND f.name = 'Parousia'
ORDER BY 
    m.date_record DESC
LIMIT 1;