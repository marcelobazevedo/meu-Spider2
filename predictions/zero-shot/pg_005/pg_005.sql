SELECT 
    k.name_kpi AS indicador,
    m.date_record AS data,
    m.value AS valor
FROM 
    measure m
JOIN 
    kpi k ON k.id = m.id_kpi_mea
ORDER BY 
    m.value DESC
LIMIT 5;