SELECT lote_id, COUNT(*) as count
FROM public.measure
WHERE date_record = (SELECT MAX(date_record) FROM public.measure)
GROUP BY lote_id;
