SELECT
  l.name AS lote,
  AVG(m.value) AS valor_medio
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
GROUP BY l.name
HAVING AVG(m.value) > 100
ORDER BY l.name;