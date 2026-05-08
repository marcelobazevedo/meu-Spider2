WITH RankedValues AS (
    SELECT 
        d.atributo,
        d.value,
        NTILE(2) OVER (PARTITION BY d.atributo ORDER BY d.value) AS percentile
    FROM 
        dado_complementar d
)
SELECT 
    atributo,
    AVG(value) AS median_value
FROM 
    RankedValues
WHERE 
    percentile = 1
GROUP BY 
    atributo;