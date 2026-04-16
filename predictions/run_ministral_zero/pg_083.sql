SELECT lote_id
FROM public.measure
WHERE id_kpi_mea = (SELECT id FROM public.kpi WHERE name_kpi = 'vaca_mastite')
AND value > 0
AND date_record = (SELECT MAX(date_record) FROM public.measure)
