WITH economic_performance AS (
    SELECT 
        m.lote_id,
        SUM(m.value) AS total_revenue,
        AVG(m.value) AS average_revenue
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
    l.name AS nome_lote,
    ep.total_revenue AS total_faturamento,
    ep.average_revenue AS media_faturamento
FROM 
    economic_performance ep
JOIN 
    lote l ON l.id = ep.lote_id
ORDER BY 
    ep.total_revenue DESC, ep.average_revenue DESC
LIMIT 1;