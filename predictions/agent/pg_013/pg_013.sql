SELECT 
    l.name AS lote,
    AVG(CASE WHEN k.name_kpi = 'fat' THEN m.value END) AS media_fat,
    AVG(CASE WHEN k.name_kpi = 'pro' THEN m.value END) AS media_pro
FROM 
    measure m
JOIN 
    farm f ON f.id = m.farm_id
JOIN 
    lote l ON l.id = m.lote_id
JOIN 
    kpi k ON k.id = m.id_kpi_mea
WHERE 
    f.name = 'Parousia'
    AND k.name_kpi IN ('fat', 'pro')
    AND m.date_record >= DATE '2026-02-01'
    AND m.date_record < DATE '2026-03-01'
GROUP BY 
    l.name
ORDER BY 
    media_fat DESC, media_pro DESC;