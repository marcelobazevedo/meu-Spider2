SELECT AVG(value) AS media_producao
FROM public.measure
JOIN public.kpi ON measure.id_kpi_mea = kpi.id
JOIN public.lote ON measure.lote_id = lote.id
WHERE kpi.name_kpi IN ('Producao', 'pro')
AND lote.type = 'C'
AND EXTRACT(YEAR FROM measure.date_record) = 2026
AND EXTRACT(MONTH FROM measure.date_record) = 1;
