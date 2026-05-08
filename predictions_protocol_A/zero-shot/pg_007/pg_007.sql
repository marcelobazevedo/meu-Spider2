SELECT 
    l.id AS lote_id, 
    AVG(m.value) AS media_custo_alimentacao
FROM 
    measure m
JOIN 
    kpi k ON k.id = m.id_kpi_mea
JOIN 
    lote l ON l.id = m.lote_id
JOIN 
    farm f ON f.id = m.farm_id
WHERE 
    k.name_kpi = 'Feed Cost'
    AND f.name = 'Parousia'
    AND DATE_TRUNC('month', m.date_record)::date >= '2026-01-01'::date
    AND DATE_TRUNC('month', m.date_record)::date < '2026-02-01'::date
GROUP BY 
    l.id;