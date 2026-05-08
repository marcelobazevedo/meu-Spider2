SELECT
  l.name AS lote,
  COUNT(*) AS quantidade_registros
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
GROUP BY l.name
HAVING COUNT(*) > 50
ORDER BY quantidade_registros DESC;