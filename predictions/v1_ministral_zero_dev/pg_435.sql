SELECT
    MAX(CASE WHEN EXTRACT(MONTH FROM m1.date_record) = 1 THEN m1.value ELSE NULL END) AS max_fat_jan,
    MAX(CASE WHEN EXTRACT(MONTH FROM m2.date_record) = 2 THEN m2.value ELSE NULL END) AS max_fat_feb,
    (MAX(CASE WHEN EXTRACT(MONTH FROM m2.date_record) = 2 THEN m2.value ELSE NULL END) -
     MAX(CASE WHEN EXTRACT(MONTH FROM m1.date_record) = 1 THEN m1.value ELSE NULL END)) AS absolute_variation
FROM
    public.measure m1
JOIN
    public.measure m2 ON m1.lote_id = m2.lote_id
JOIN
    public.kpi k ON m1.id_kpi_mea = k.id AND k.name_kpi = 'fat'
WHERE
    m1.lote_id IN (SELECT id FROM public.lote WHERE name = 'E')
    AND m1.date_record BETWEEN '2026-01-01' AND '2026-01-31'
    AND m2.date_record BETWEEN '2026-02-01' AND '2026-02-28'
    AND m1.farm_id = m2.farm_id;
