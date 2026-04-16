SELECT lote_id, COUNT(DISTINCT id_kpi_mea) AS kpi_count
FROM public.measure
WHERE date_record = (SELECT MAX(date_record) FROM public.measure)
GROUP BY lote_id
