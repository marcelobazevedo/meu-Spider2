SELECT l.name AS lote,
       AVG(m.value) AS media_volume_produzido
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
WHERE l.name = 'Lote B'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name;