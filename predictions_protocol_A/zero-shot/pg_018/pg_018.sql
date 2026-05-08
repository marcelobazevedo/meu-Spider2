WITH filtered_data AS (
    SELECT 
        m.lote_id,
        AVG(m.value) AS avg_receita
    FROM 
        measure m
    JOIN 
        kpi k ON k.id = m.id_kpi_mea
    JOIN 
        farm f ON f.id = m.farm_id
    WHERE 
        k.name_kpi = 'Receita do Leite'
        AND f.name = 'Parousia'
        AND DATE_TRUNC('year', m.date_record) = '2026-01-01'::date
    GROUP BY 
        m.lote_id
)
SELECT 
    l.id AS lote,
    AVG(m.value) AS avg_receita
FROM 
    filtered_data fd
JOIN 
    measure m ON m.lote_id = fd.lote_id
JOIN 
    lote l ON l.id = m.lote_id
ORDER BY 
    avg_receita DESC
LIMIT 1;