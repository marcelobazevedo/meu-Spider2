SELECT
  l.name AS lote,
  COUNT(*) AS total_registros
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
WHERE m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'
GROUP BY l.name
ORDER BY l.name;