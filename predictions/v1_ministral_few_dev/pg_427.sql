SELECT MAX(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 1 THEN m.value END) AS max_feed_cost_january,
       MAX(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 2 THEN m.value END) AS max_feed_cost_february,
       MAX(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 2 THEN m.value END) -
       MAX(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 1 THEN m.value END) AS absolute_variation
FROM public.measure m
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE m.lote_id IN (SELECT id FROM public.lote WHERE name = 'Lote E')
  AND k.name_kpi = 'Feed Cost'
  AND EXTRACT(YEAR FROM m.date_record) = 2026
  AND EXTRACT(MONTH FROM m.date_record) IN (1, 2);
