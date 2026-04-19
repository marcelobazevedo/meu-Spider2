SELECT
    ABS(
        MIN(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 1 THEN m.value END) -
        MIN(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 2 THEN m.value END)
    ) AS variacao_absoluta_min_feed_cost
FROM
    public.measure m
JOIN
    public.kpi k ON m.id_kpi_mea = k.id
JOIN
    public.lote l ON m.lote_id = l.id
WHERE
    k.name_kpi = 'Feed Cost'
    AND l.name = 'Lote N'
    AND EXTRACT(YEAR FROM m.date_record) = 2026
    AND EXTRACT(MONTH FROM m.date_record) IN (1, 2)
