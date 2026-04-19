SELECT lote.name, AVG(m1.value / m2.value) AS avg_ratio
FROM public.measure m1
JOIN public.measure m2 ON m1.lote_id = m2.lote_id AND m1.date_record = m2.date
