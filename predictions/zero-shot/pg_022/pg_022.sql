WITH valor_por_indicador AS (
    SELECT 
        dc.atributo,
        dc.value
    FROM dado_complementar dc
),
mediana_por_indicador AS (
    SELECT 
        atributo,
        PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY value) AS mediana
    FROM valor_por_indicador
    GROUP BY atributo
)
SELECT 
    atributo,
    mediana
FROM mediana_por_indicador
ORDER BY atributo;