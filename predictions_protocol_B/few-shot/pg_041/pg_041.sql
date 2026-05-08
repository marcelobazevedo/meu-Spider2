SELECT
  l.name AS lote,
  COUNT(*) AS quantidade_registros
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
GROUP BY l.name
HAVING COUNT(*) > 50;