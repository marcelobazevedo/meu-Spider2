SELECT lote.name AS lote, AVG(m.value) AS media_feed_cost
FROM public.measure m
JOIN public.lote ON m.lote_id = public.lote.id
JOIN public.kpi ON m.id_kpi_mea = public.kpi.id
JOIN public.farm ON m.farm_id = public.farm.id
WHERE public.farm.name = 'Parousia'
AND public.kpi.name_kpi = 'Feed Cost'
GROUP BY lote.name
ORDER BY media_feed_cost DESC, lote.name ASC
LIMIT 3;
