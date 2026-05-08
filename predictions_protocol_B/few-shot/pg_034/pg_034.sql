SELECT
  l.name AS lote,
  AVG(m.value)::numeric AS media_valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
GROUP BY l.name
ORDER BY media_valor DESC
LIMIT 1;