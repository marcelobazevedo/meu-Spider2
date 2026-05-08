WITH lote_producao AS (
    SELECT 
        m.lote_id,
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
        AND m.date_record >= DATE_TRUNC('month', '2026-02-01'::date)::date
        AND m.date_record < DATE_TRUNC('month', '2026-03-01'::date)::date
    GROUP BY 
        m.lote_id
)
SELECT 
    (SELECT total_producao FROM lote_producao WHERE lote_id = 1) - 
    (SELECT total_producao FROM lote_producao WHERE lote_id = 2) AS diferenca_producao;