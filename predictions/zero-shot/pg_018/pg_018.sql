SELECT 
    DATE_TRUNC('month', m.date_record)::date AS mes,
    SUM(m.value) AS total_producao
FROM 
    measure m
JOIN 
    kpi k ON k.id = m.id_kpi_mea
JOIN 
    farm f ON f.id = m.farm_id
WHERE 
    k.name_kpi = 'Producao'
    AND f.name = 'Parousia'
GROUP BY 
    mes
ORDER BY 
    mes;