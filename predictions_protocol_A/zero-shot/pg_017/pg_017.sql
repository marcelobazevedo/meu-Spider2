WITH filtered_data AS (
    SELECT 
        m.lote_id,
        m.date_record,
        m.value AS receita_leite,
        (SELECT value FROM measure WHERE lote_id = m.lote_id AND id_kpi_mea = (SELECT id FROM kpi WHERE name_kpi = 'Feed Cost') AND date_record = m.date_record) AS custo_alimentacao
    FROM 
        measure m
    JOIN 
        kpi k ON k.id = m.id_kpi_mea
    JOIN 
        lote l ON l.id = m.lote_id
    WHERE 
        k.name_kpi = 'Receita do Leite'
        AND l.name = 'A'
        AND m.date_record >= DATE_TRUNC('month', '2026-01-01'::date)::date
        AND m.date_record < DATE_TRUNC('month', '2026-04-01'::date)::date
)
SELECT 
    AVG(receita_leite - custo_alimentacao) AS margem_lucro_media
FROM 
    filtered_data;