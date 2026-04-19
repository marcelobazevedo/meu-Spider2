SELECT l.name AS lote_name, m.date_record, m.value
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.l
