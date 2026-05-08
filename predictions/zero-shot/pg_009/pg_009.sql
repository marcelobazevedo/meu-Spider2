WITH avg_values AS (
    SELECT 
        k.name_kpi,
        AVG(m.value) AS avg_value
    FROM measure m
    JOIN kpi k ON k.id = m.id_kpi_mea
    GROUP BY k.name_kpi
)
SELECT 
    name_kpi
FROM avg_values
ORDER BY avg_value DESC
LIMIT 1;