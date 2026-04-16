SELECT
    (value - lag(value) OVER (PARTITION BY farm_id ORDER BY date_record)) /
    lag(value) OVER (PARTITION BY farm_id ORDER BY date_record) * 100 AS var_perc
FROM measure
WHERE
    id_kpi_mea = (SELECT id FROM kpi WHERE name_kpi = 'Consumo')
    AND farm_id = (SELECT id FROM farm WHERE name = 'Parousia')
    AND date_record IN ('2026-01-01', '2026-02-01')
ORDER BY date_record DESC
LIMIT 1;
