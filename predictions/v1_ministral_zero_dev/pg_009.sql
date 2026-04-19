SELECT
    kpi.name_kpi,
    COUNT(measure.id) AS quantidade_registros
FROM
    public.kpi
LEFT JOIN
    public.measure ON kpi.id = measure.id_kpi_mea
GROUP BY
    kpi.name_kpi
HAVING
    COUNT(measure.id) > 0;
