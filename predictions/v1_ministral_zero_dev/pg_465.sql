SELECT
    ABS(AVG(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 2 THEN m.value ELSE NULL END) -
         AVG(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 1 THEN m.value ELSE NULL END)) AS variacao_absoluta_media_fat
FROM
    public.measure m
JOIN
    public.kpi k ON m.id_kpi_mea = k.id
WHERE
    k.name_kpi = 'fat'
    AND m.lote_id = (SELECT id FROM public.lote WHERE name = 'Lote N')
    AND EXTRACT(YEAR FROM m.date_record) = 2026
GROUP BY
    m.lote_id;
