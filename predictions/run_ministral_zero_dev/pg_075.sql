SELECT
    (value - LAG(value) OVER (ORDER BY date_record)) / LAG(value) OVER (ORDER BY date_record) * 100 AS variacao_percentual
FROM measure
WHERE
    farm_id = (SELECT id FROM farm WHERE name = 'Parousia')
    AND id_kpi_mea = (SELECT id FROM kpi WHERE name_kpi IN ('Producao', 'pro'))
    AND date_record BETWEEN '2026-01-01' AND '2026-02-28'
ORDER BY date_record
LIMIT 2;
