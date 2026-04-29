SELECT 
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
    AND DATE_TRUNC('year', m.date_record) = '2026-01-01'::date;