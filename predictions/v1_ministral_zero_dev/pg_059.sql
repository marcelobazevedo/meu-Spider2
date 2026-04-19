SELECT SUM(value) AS value
FROM public.measure
JOIN public.farm ON measure.farm_id = farm.id
WHERE farm.name = 'Parousia'
AND measure.id_kpi_mea IN (
    SELECT id FROM public.kpi WHERE name_kpi IN ('Producao', 'pro')
)
AND EXTRACT(YEAR FROM measure.date_record) = 2026
AND EXTRACT(MONTH FROM measure.date_record) = 1;
