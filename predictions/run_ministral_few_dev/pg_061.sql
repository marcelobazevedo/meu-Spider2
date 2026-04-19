SELECT SUM(value) AS consumo_total
FROM public.measure
JOIN public.kpi ON public.measure.id_kpi_mea = public.kpi.id
JOIN public.farm ON public.measure.farm_id = public.farm.id
WHERE public.farm.name = 'Parousia'
AND public.kpi.name_kpi = 'Consumo'
AND EXTRACT(MONTH FROM public.measure.date_record) = 1
AND EXTRACT(YEAR FROM public.measure.date_record) = 2026;
