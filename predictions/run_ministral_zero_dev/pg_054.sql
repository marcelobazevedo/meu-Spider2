SELECT lote.name, AVG(measure.value) AS Feed_Cost
FROM public.measure
JOIN public.kpi ON measure.id_kpi_mea = kpi.id AND kpi.name_kpi = 'Feed Cost'
JOIN public.lote ON measure.lote_id = lote.id
GROUP BY lote.id, lote.name
ORDER BY AVG(measure.value) ASC, lote.name ASC
LIMIT 1;
