SELECT lote_id, value
FROM public.measure
WHERE id_kpi_mea = (SELECT id FROM public.kpi WHERE name_kpi = 'DEL')
ORDER BY date_record DESC
LIMIT 1;
