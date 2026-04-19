SELECT lote.id
FROM public.measure m
JOIN public.lote ON m.lote_id = public.lote.id
WHERE m.id_kpi_mea = (SELECT id FROM public.kpi WHERE name_kpi = 'vaca_mastite')
AND m.value > 0
AND m.date_record = (SELECT MAX(date_record) FROM public.measure)
