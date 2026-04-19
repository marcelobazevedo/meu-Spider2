SELECT MIN(value) AS min_producao
FROM public.measure
JOIN public.kpi ON measure.id_kpi_mea = kpi.id
WHERE kpi.name_kpi IN ('Producao', 'pro')
AND EXTRACT(YEAR FROM measure.date_record) = 2026
AND EXTRACT(MONTH FROM measure.date_record) = 1
AND measure.lote_id IN (
    SELECT id FROM public.lote
    WHERE name = 'B' OR name = 'Lote B'
);
