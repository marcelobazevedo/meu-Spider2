SELECT ROUND(AVG(m.value)::numeric, 4) AS media_producao
FROM public.measure m
JOIN public.lote l ON
