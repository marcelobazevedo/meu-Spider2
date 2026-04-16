SELECT ABS(value - lag(value) OVER (PARTITION BY farm_id ORDER BY date_record)) AS Feed_Cost
FROM public.measure
JOIN public.kpi ON public.measure.id_kpi_mea = public.kpi.id
JOIN public.farm ON public.measure.farm_id = public.farm.id
WHERE public.kpi.name_kpi = 'Feed Cost'
AND public.farm.name = 'Parousia'
AND date_record BETWEEN '2026-01-01' AND '2026-02-28'
AND date_record IN ('2026-01-01', '2026-02-01')
