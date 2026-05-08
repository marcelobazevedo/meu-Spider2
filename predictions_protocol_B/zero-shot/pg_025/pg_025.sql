SELECT 
    k.name_kpi AS indicador,
    COUNT(m.id) AS total_registros
FROM 
    measure m
JOIN 
    kpi k ON k.id = m.id_kpi_mea
WHERE 
    DATE_TRUNC('year', m.date_record) = '2026-01-01'::date
GROUP BY 
    k.name_kpi;