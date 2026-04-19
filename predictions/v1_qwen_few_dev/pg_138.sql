SELECT SUM(m.value) AS total_fat
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public
