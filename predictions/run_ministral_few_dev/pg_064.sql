SELECT value
FROM public.measure
JOIN public.kpi ON public.measure.id_kpi_mea = public.kpi.id
JOIN public.farm ON public.measure.farm_id = public.farm.id
WHERE public.kpi.name_kpi = 'Feed Cost'
AND public.farm.name = 'Parousia'
AND EXTRACT(MONTH FROM public.measure.date_record) = 2
AND EXTRACT(YEAR FROM public.measure.date_record) = 2026;
