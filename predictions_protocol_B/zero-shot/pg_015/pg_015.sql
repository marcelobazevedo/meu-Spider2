SELECT 
    k.name_kpi AS indicador,
    MAX(m.value) AS maximo,
    MIN(m.value) AS minimo
FROM 
    measure m
JOIN 
    kpi k ON k.id = m.id_kpi_mea
GROUP BY 
    k.name_kpi;