SELECT MIN(value) AS gordura
FROM public.measure
JOIN public.kpi ON public.measure.id_kpi_mea = public.kpi.id
JOIN public.lote ON public.measure.lote_id = public.lote.id
JOIN public.farm ON public.measure.farm_id = public.farm.id
WHERE public.kpi.name_kpi = 'fat'
AND public.lote.name = 'Lote A'
AND public.farm.name = 'Parousia';
