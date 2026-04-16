SELECT MIN(value) AS vaca_mastite
FROM public.measure
JOIN public.kpi ON public.measure.id_kpi_mea = public.kpi.id
JOIN public.lote ON public.measure.lote_id = public.lote.id
JOIN public.farm ON public.measure.farm_id = public.farm.id
WHERE public.kpi.name_kpi = 'vaca_mastite'
AND public.lote.name = 'D'
AND public.farm.name = 'Parousia';
