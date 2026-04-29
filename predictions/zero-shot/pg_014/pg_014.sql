WITH filtered_measures AS (
    SELECT 
        m.lote_id,
        m.date_record,
        m.value
    FROM 
        measure m
    JOIN 
        farm f ON m.farm_id = f.id
    JOIN 
        kpi k ON m.id_kpi_mea = k.id
    WHERE 
        f.name = 'Parousia'
        AND k.name_kpi = 'Total Feed Cost'
        AND DATE_TRUNC('month', m.date_record)::date >= '2026-02-01'::date
        AND DATE_TRUNC('month', m.date_record)::date < '2026-03-01'::date
)
SELECT 
    lote_id AS lote,
    date_record AS data,
    value AS valor
FROM 
    filtered_measures
ORDER BY 
    value DESC, 
    date_record DESC
LIMIT 3;