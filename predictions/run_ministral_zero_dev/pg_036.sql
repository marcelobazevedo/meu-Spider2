SELECT SUM(value) AS total_consumo
FROM public.measure
JOIN public.lote ON public.measure.lote_id = public.lote.id
JOIN public.kpi ON public.measure.id_kpi_mea = public.kpi.id
JOIN public.farm ON public.measure.farm_id = public.farm.id
WHERE public.lote.name = 'D' AND public.farm.name = 'Parousia' AND public.kpi.name_kpi = 'Consumo';
