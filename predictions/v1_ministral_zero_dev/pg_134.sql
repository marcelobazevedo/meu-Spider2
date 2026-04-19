SELECT SUM(value) AS total_fat
FROM public.measure
JOIN public.kpi ON public.measure.id_kpi_mea = public.kpi.id
JOIN public.lote ON public.measure.lote_id = public.lote.id
WHERE public.kpi.name_kpi = 'fat'
AND public.lote.name = 'Lote A'
AND EXTRACT(YEAR FROM public.measure.date_record) = 2026
AND EXTRACT(MONTH FROM public.measure.date_record) = 1;
