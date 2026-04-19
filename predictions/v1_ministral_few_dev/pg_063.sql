SELECT value
FROM public.measure
JOIN public.kpi ON measure.id_kpi_mea = kpi.id
JOIN public.farm ON measure.farm_id = farm.id
WHERE kpi.name_kpi = 'Feed Cost'
AND farm.name = 'Parousia'
AND EXTRACT(MONTH FROM measure.date_record) = 1
AND EXTRACT(YEAR FROM measure.date_record) = 2026;
