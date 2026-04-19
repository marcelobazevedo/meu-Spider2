SELECT l.name AS lote_name, AVG(m.value) AS media_feed_cost
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Feed Cost'
GROUP BY l.id, l.name
ORDER BY media_feed_cost DESC, l.name ASC
LIMIT 3;
