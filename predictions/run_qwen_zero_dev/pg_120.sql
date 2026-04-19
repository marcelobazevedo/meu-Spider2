SELECT MIN(value) AS min_feed_cost
FROM public.measure
JOIN public.lote ON measure.lote_id = lote.id
JOIN public.kpi ON measure.id_kpi_mea = kpi.id
WHERE lote.name = 'A'
AND kpi.name_kpi = 'Feed Cost'
AND date_record >= '2026-01-01'
AND date_record <= '2026-01-31';
