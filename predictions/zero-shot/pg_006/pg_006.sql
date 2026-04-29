WITH filtered_data AS (
    SELECT 
        m.lote_id,
        AVG(m.value) AS avg_consumo_medio
    FROM 
        measure m
    JOIN 
        kpi k ON k.id = m.id_kpi_mea
    JOIN 
        farm f ON f.id = m.farm_id
    WHERE 
        k.name_kpi = 'consumo_medio'
        AND f.name = 'Parousia'
        AND DATE_TRUNC('month', m.date_record) = '2026-02-01'::date
    GROUP BY 
        m.lote_id
)
SELECT 
    l.id AS lote,
    fd.avg_consumo_medio AS media_consumo_medio
FROM 
    filtered_data fd
JOIN 
    lote l ON l.id = fd.lote_id
ORDER BY 
    fd.avg_consumo_medio DESC
LIMIT 1;