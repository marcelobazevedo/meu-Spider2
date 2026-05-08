WITH lote_values AS (
    SELECT 
        l.id AS lote_id,
        MAX(m.value) - MIN(m.value) AS amplitude
    FROM 
        measure m
    JOIN 
        lote l ON m.lote_id = l.id
    GROUP BY 
        l.id
)
SELECT 
    lote_id,
    amplitude
FROM 
    lote_values
ORDER BY 
    amplitude DESC
LIMIT 1;