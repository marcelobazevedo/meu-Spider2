SELECT
    MAX(CASE WHEN EXTRACT(MONTH FROM m1.date_record) = 1 THEN m1.value ELSE NULL END) AS max_fat_january,
    MAX(CASE WHEN EXTRACT(MONTH FROM m2.date_record) = 2 THEN m2.value ELSE NULL END) AS max_fat_february,
    (MAX(CASE WHEN EXTRACT(MONTH FROM m2.date_record) = 2 THEN m2.value ELSE NULL END) -
     MAX(CASE WHEN EXTRACT(MONTH FROM m1.date_record) = 1 THEN m1.value ELSE NULL END)) AS absolute_variation
FROM
    public.measure m1
JOIN
    public.measure m2 ON m1.lote_id = m2.lote_id
JOIN
    public.kpi k ON m1.id_kpi_mea = k.id AND k.name_kpi = 'fat'
WHERE
    m1.lote_id = (SELECT id FROM public.lote WHERE name = 'Lote N')
    AND m2.lote_id = (SELECT id FROM public.lote WHERE name = 'Lote N')
    AND EXTRACT(YEAR FROM m1.date_record) = 2026
    AND EXTRACT(YEAR FROM m2.date_record) = 2026;
