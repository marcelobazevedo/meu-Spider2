SELECT SUM(value) AS vaca_mastite
FROM public.measure
JOIN public.kpi ON measure.id_kpi_mea = kpi.id
JOIN public.lote ON measure.lote_id = lote.id
WHERE kpi.name_kpi = 'vaca_mastite'
AND lote.type = 'B'
AND EXTRACT(YEAR FROM measure.date_record) = 2026
AND EXTRACT(MONTH FROM measure.date_record) = 1;
