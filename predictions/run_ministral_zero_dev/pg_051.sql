SELECT lote.name, AVG(measure.value) AS avg_consumo
FROM public.measure
JOIN public.lote ON measure.lote_id = lote.id
JOIN public.kpi ON measure.id_kpi_mea = kpi.id
WHERE kpi.name_kpi = 'Consumo'
GROUP BY lote.id, lote.name
ORDER BY avg_consumo ASC, lote.name ASC
LIMIT 1;
