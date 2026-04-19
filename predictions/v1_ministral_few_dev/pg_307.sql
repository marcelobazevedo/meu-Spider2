SELECT MAX(m1.value) FILTER (WHERE EXTRACT(MONTH FROM m1.date_record) = 1) AS max_fat_january,
       MAX(m2.value) FILTER (WHERE EXTRACT(MONTH FROM m2.date_record) = 2) AS max_fat_february,
       (MAX(m2.value) FILTER (WHERE EXTRACT(MONTH FROM m2.date_record) = 2) -
        MAX(m1.value) FILTER (WHERE EXTRACT(MONTH FROM m1.date_record) = 1)) AS absolute_variation
FROM public.measure m1
JOIN public.measure m2 ON m1.lote_id = m2.lote_id AND m1.farm_id = m2.farm_id
JOIN public.kpi k ON k.id = m1.id_kpi_mea AND k.name_kpi = 'fat'
WHERE m1.lote_id IN (SELECT id FROM public.lote WHERE name = 'Lote A')
  AND m1.date_record BETWEEN '2026-01-01' AND '2026-01-31'
  AND m2.date_record BETWEEN '2026-02-01' AND '2026-02-28';
