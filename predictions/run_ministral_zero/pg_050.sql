SELECT lote.name AS lote, AVG(measure.value) AS media_consumo
FROM public.measure
JOIN public.lote ON measure.lote_id = lote.id
JOIN public.kpi ON measure.id_kpi_mea = kpi.id
WHERE kpi.name_kpi = 'Consumo'
GROUP BY lote.id, lote.name
ORDER BY media_consumo DESC, lote.name ASC;
