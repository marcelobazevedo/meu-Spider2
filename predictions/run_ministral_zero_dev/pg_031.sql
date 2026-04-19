SELECT AVG(value) AS media_producao
FROM public.measure
JOIN public.lote ON public.measure.lote_id = public.lote.id
JOIN public.farm ON public.measure.farm_id = public.farm.id
JOIN public.kpi ON public.measure.id_kpi_mea = public.kpi.id
WHERE public.lote.name = 'Lote A' AND public.farm.name = 'Parousia' AND public.kpi.name_kpi IN ('Producao', 'pro') AND public.kpi.type_measure = 'value';
