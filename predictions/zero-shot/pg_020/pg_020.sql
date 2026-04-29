WITH filtered_measures AS (
    SELECT 
        m.lote_id,
        meh.payload->>'quality_score'::numeric AS quality_score,
        m.date_record
    FROM 
        measure m
    JOIN 
        kpi k ON k.id = m.id_kpi_mea
    JOIN 
        farm f ON f.id = m.farm_id
    JOIN 
        measure_event_history meh ON meh.measure_id = m.id
    WHERE 
        k.name_kpi = 'Producao'
        AND f.name = 'Parousia'
        AND m.date_record >= DATE_TRUNC('month', '2026-01-01'::date)::date
        AND m.date_record < DATE_TRUNC('month', '2026-03-01'::date)::date
)
SELECT 
    l.id AS lote,
    AVG(fm.quality_score) AS media_quality_score
FROM 
    filtered_measures fm
JOIN 
    lote l ON l.id = fm.lote_id
GROUP BY 
    l.id;