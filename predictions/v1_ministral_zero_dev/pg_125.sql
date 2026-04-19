SELECT AVG(value) AS media_consumo
FROM public.measure
JOIN public.kpi ON measure.id_kpi_mea = kpi.id
JOIN public.lote ON measure.lote_id = lote.id
WHERE kpi.name_kpi = 'Consumo'
AND lote.name = 'Lote A'
AND EXTRACT(MONTH FROM measure.date_record) = 1
AND EXTRACT(YEAR FROM measure.date_record) = 2026;
