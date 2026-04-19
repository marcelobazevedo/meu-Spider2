SELECT AVG(value) AS proteina_media
FROM public.measure
JOIN public.kpi ON public.measure.id_kpi_mea = public.kpi.id
JOIN public.farm ON public.measure.farm_id = public.farm.id
WHERE public.kpi.name_kpi = 'pro'
AND public.farm.name = 'Parousia'
AND EXTRACT(YEAR FROM public.measure.date_record) = 2026
AND EXTRACT(MONTH FROM public.measure.date_record) = 1;
