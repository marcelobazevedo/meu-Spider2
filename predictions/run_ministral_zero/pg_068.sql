SELECT value
FROM public.measure
JOIN public.kpi ON public.measure.id_kpi_mea = public.kpi.id
JOIN public.farm ON public.measure.farm_id = public.farm.id
WHERE public.farm.name = 'Parousia'
AND public.kpi.name_kpi = 'fat'
AND EXTRACT(MONTH FROM public.measure.date_record) = 2
AND EXTRACT(YEAR FROM public.measure.date_record) = 2026
GROUP BY public.measure.id_kpi_mea, public.measure.farm_id, public.measure.date_record
ORDER BY public.measure.date_record DESC
LIMIT 1;
