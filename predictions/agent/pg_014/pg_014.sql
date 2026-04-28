SELECT l.name AS lote, SUM(m.value) AS total_volume
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
WHERE m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY total_volume DESC;