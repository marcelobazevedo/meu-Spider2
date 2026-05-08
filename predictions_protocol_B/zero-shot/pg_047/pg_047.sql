WITH RankedValues AS (
    SELECT 
        l.id AS lote_id,
        m.value,
        NTILE(2) OVER (PARTITION BY l.id ORDER BY m.value) AS percentile
    FROM 
        measure m
    JOIN 
        lote l ON m.lote_id = l.id
    WHERE 
        f.name = 'Parousia'
)
SELECT 
    lote_id,
    AVG(value) AS median_value
FROM 
    RankedValues
WHERE 
    percentile = 1
GROUP BY 
    lote_id;