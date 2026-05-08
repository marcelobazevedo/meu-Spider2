WITH kpi_values AS (
    SELECT 
        k.name_kpi,
        MAX(m.value) - MIN(m.value) AS amplitude
    FROM 
        measure m
    JOIN 
        kpi k ON k.id = m.id_kpi_mea
    GROUP BY 
        k.name_kpi
)
SELECT 
    name_kpi, 
    amplitude
FROM 
    kpi_values
ORDER BY 
    amplitude DESC
LIMIT 1;