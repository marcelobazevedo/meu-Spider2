SELECT 
    k.name_kpi AS indicador,
    m.value AS menor_valor
FROM 
    measure m
JOIN 
    kpi k ON k.id = m.id_kpi_mea
ORDER BY 
    m.value ASC
LIMIT 1;