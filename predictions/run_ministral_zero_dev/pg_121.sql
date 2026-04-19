SELECT AVG(value) AS media_feed_cost
FROM public.measure
JOIN public.kpi ON public.measure.id_kpi_mea = public.kpi.id
JOIN public.lote ON public.measure.lote_id = public.lote.id
WHERE public.kpi.name_kpi = 'Feed Cost'
AND public.lote.name = 'Lote A'
AND EXTRACT(MONTH FROM public.measure.date_record) = 2
AND EXTRACT(YEAR FROM public.measure.date_record) = 2026;
