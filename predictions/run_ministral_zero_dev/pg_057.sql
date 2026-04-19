SELECT lote.name, AVG(measure.value) AS avg_del
FROM public.measure
JOIN public.lote ON measure.lote_id = lote.id
JOIN public.kpi ON measure.id_kpi_mea = kpi.id
WHERE kpi.name_kpi = 'DEL'
GROUP BY lote.id, lote.name
ORDER BY avg_del ASC, lote.name ASC
LIMIT 1;
