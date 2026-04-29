SELECT 
    l.id AS lote_id,
    l.name AS lote_name,
    SUM(m.value) AS total_producao
FROM 
    measure m
JOIN 
    kpi k ON k.id = m.id_kpi_mea
JOIN 
    lote l ON l.id = m.lote_id
WHERE 
    k.name_kpi = 'Producao'
    AND DATE_TRUNC('month', m.date_record)::date >= '2026-02-01'::date
    AND DATE_TRUNC('month', m.date_record)::date < '2026-03-01'::date
GROUP BY 
    l.id, l.name
ORDER BY 
    lote_id;