WITH valor_por_lote AS (
    SELECT 
        l.id AS lote_id,
        PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY m.value) AS mediana_valor
    FROM measure m
    JOIN lote l ON m.lote_id = l.id
    GROUP BY l.id
)
SELECT 
    AVG(mediana_valor) AS mediana_aproximada
FROM valor_por_lote;