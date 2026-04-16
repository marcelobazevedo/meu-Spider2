SELECT lote.name AS lote, AVG(m.value) AS media_feed_cost
FROM public.measure m
JOIN public.kpi k ON m.id_kpi_mea = k.id AND k.name_kpi = 'Feed Cost'
JOIN public.lote l ON m.lote_id = l.id
JOIN public.farm f ON m.farm_id = f.id AND f.name = 'Parousia'
GROUP BY lote.id, lote.name
ORDER BY media_feed_cost DESC, lote.name ASC
LIMIT 1;
