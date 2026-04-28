SELECT SUM(m.value) AS total_ingestao
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
WHERE l.name = 'Lote C'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01';