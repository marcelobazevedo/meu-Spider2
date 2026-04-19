SELECT MAX(value) AS maximo_producao
FROM public.measure
JOIN public.lote ON measure.lote_id = lote.id
JOIN public.kpi ON measure.id_kpi_mea = kpi.id
WHERE lote.type = 'A'
AND kpi.name_kpi IN ('Producao', 'pro')
AND EXTRACT(MONTH FROM measure.date_record) = 1
AND EXTRACT(YEAR FROM measure.date_record) = 2026;
