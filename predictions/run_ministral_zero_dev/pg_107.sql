SELECT MAX(value) AS maximo_producao
FROM public.measure
JOIN public.kpi ON public.measure.id_kpi_mea = public.kpi.id
JOIN public.lote ON public.measure.lote_id = public.lote.id
WHERE public.kpi.name_kpi IN ('Producao', 'pro')
AND public.lote.type = 'A'
AND EXTRACT(MONTH FROM public.measure.date_record) = 2
AND EXTRACT(YEAR FROM public.measure.date_record) = 2026;
