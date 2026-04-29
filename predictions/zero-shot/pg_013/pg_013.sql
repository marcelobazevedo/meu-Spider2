SELECT 
    l.id AS lote_id,
    l.name AS lote_name,
    AVG(CASE WHEN k.name_kpi = 'fat' THEN m.value END) AS media_gordura,
    AVG(CASE WHEN k.name_kpi = 'pro' THEN m.value END) AS media_proteina
FROM 
    measure m
JOIN 
    kpi k ON k.id = m.id_kpi_mea
JOIN 
    lote l ON l.id = m.lote_id
JOIN 
    farm f ON f.id = m.farm_id
WHERE 
    f.name = 'Parousia'
    AND m.date_record >= DATE_TRUNC('month', '2026-02-01'::date)::date
    AND m.date_record < DATE_TRUNC('month', '2026-03-01'::date)::date
GROUP BY 
    l.id, l.name;