SELECT SUM(value) AS consumo_total
FROM public.measure
JOIN public.farm ON measure.farm_id = farm.id
WHERE farm.name = 'Parousia'
AND EXTRACT(MONTH FROM measure.date_record) = 2
AND EXTRACT(YEAR FROM measure.date_record) = 2026
AND measure.id_kpi_mea IN (
    SELECT id FROM public.kpi WHERE name_kpi = 'Consumo'
)
