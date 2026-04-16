SELECT AVG(m.value) AS avg_del
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id
