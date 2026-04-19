SELECT SUM(m.value) AS total
FROM public.measure m
JOIN public.lote l ON m.lote_id
