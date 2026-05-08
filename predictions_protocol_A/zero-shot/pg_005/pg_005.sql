WITH roi_data AS (
    SELECT 
        l.id AS lote_id,
        l.name AS lote_name,
        SUM(m.value) AS total_receita,
        (SELECT SUM(value) FROM measure WHERE farm_id = f.id AND date_record >= '2026-05-01' AND date_record < '2026-06-01') AS total_investimento
    FROM 
        measure m
    JOIN 
        lote l ON m.lote_id = l.id
    JOIN 
        farm f ON m.farm_id = f.id
    WHERE 
        f.name = 'Parousia' AND
        m.date_record >= '2026-05-01' AND
        m.date_record < '2026-06-01'
    GROUP BY 
        l.id, l.name
)
SELECT 
    lote_id,
    lote_name,
    (total_receita - total_investimento) / NULLIF(total_investimento, 0) AS roi
FROM 
    roi_data
ORDER BY 
    roi ASC
LIMIT 1;