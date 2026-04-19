SELECT lote.name, AVG(m.value) AS avg_del
FROM public.measure m
JOIN public.lote ON m.lote_id = public.lote.id
JOIN public.kpi ON m.id_kpi_mea = public.kpi.id
WHERE public.kpi.name_kpi = 'DEL'
GROUP BY lote.id, lote.name
ORDER BY avg_del ASC, lote.name ASC
LIMIT 1;
