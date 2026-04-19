SELECT MIN(value) AS pro
FROM public.measure
JOIN public.lote ON measure.lote_id = lote.id
JOIN public.kpi ON measure.id_kpi_mea = kpi.id
WHERE lote.type = 'B'
AND kpi.name_kpi = 'pro'
AND EXTRACT(MONTH FROM measure.date_record) = 1
AND EXTRACT(YEAR FROM measure.date_record) = 2026;
