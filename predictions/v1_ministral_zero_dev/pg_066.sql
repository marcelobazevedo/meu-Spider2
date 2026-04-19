SELECT AVG(value) AS DEL
FROM public.measure
JOIN public.farm ON measure.farm_id = farm.id
WHERE farm.name = 'Parousia'
AND measure.id_kpi_mea = (SELECT id FROM public.kpi WHERE name_kpi = 'DEL')
AND EXTRACT(MONTH FROM measure.date_record) = 2
AND EXTRACT(YEAR FROM measure.date_record) = 2026;
