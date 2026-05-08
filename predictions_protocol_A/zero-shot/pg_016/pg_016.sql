SELECT 
    l.id AS lote_id, 
    COUNT(m.id) AS quantidade_registros_producao
FROM 
    measure m
JOIN 
    kpi k ON k.id = m.id_kpi_mea
JOIN 
    lote l ON l.id = m.lote_id
JOIN 
    farm f ON f.id = m.farm_id
WHERE 
    k.name_kpi = 'Producao' AND
    f.name = 'Parousia'
GROUP BY 
    l.id;