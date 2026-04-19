SELECT lote.name, measure.date_record, measure.value
FROM public.measure
JOIN public.lote ON measure.lote_id = lote.id
