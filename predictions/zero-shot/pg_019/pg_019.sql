SELECT 
    k.name_kpi,
    MIN(m.date_record) AS primeiro_dia_com_registro
FROM 
    measure m
JOIN 
    kpi k ON k.id = m.id_kpi_mea
GROUP BY 
    k.name_kpi
ORDER BY 
    k.name_kpi;