SELECT
    (value - LAG(value) OVER (PARTITION BY farm_id ORDER BY date_record)) /
    LAG(value) OVER (PARTITION BY farm_id ORDER BY date_record) * 100 AS variation_percentual
FROM
    public.measure
JOIN
    public.farm ON measure.farm_id = farm.id
WHERE
    farm.name = 'Parousia'
    AND id_kpi_mea = (SELECT id FROM public.kpi WHERE name_kpi = 'DEL')
    AND date_record IN ('2026-01-01', '2026-02-01')
ORDER BY
    date_record DESC
LIMIT 1;
