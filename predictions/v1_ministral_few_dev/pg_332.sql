SELECT MIN(m1.value) FILTER (WHERE m1.date_record = '2026-01-01') AS min_feed_cost_jan,
       MIN(m2.value) FILTER (WHERE m2.date_record = '2026-02-01') AS min_feed_cost_feb,
       (MIN(m2.value) FILTER (WHERE m2.date_record = '2026-02-01') - MIN(m1.value) FILTER (WHERE m1.date_record = '2026-01-01')) AS absolute_variation
FROM public.measure m1
JOIN public.measure m2 ON m1.lote_id = m2.lote_id AND m1.farm_id = m2.farm_id
JOIN public.kpi k ON k.id = m1.id_kpi_mea AND k.name_kpi = 'Feed Cost'
WHERE m1.lote_id IN (SELECT id FROM public.lote WHERE name = 'Lote B')
