SELECT lote.name AS lote, AVG(measure.value) AS media_DEL
FROM public.measure
JOIN public.lote ON measure.lote_id = lote.id
JOIN public.farm ON measure.farm_id = farm.id
JOIN public.kpi ON measure.id_kpi_mea = kpi.id
WHERE farm.name = 'Parousia' AND kpi.name_kpi = 'DEL'
GROUP BY lote.id, lote.name
ORDER BY media_DEL DESC, lote.name ASC
LIMIT 3;
