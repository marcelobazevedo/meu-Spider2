WITH lote_amplitude AS (
    SELECT 
        l.id AS lote_id,
        l.name AS lote,
        MAX(m.value) - MIN(m.value) AS amplitude
    FROM measure m
    JOIN lote l ON m.lote_id = l.id
    JOIN kpi k ON m.id_kpi_mea = k.id
    WHERE k.name_kpi = 'Producao'
    GROUP BY l.id, l.name
)
SELECT 
    lote
FROM lote_amplitude
ORDER BY amplitude DESC
LIMIT 1;