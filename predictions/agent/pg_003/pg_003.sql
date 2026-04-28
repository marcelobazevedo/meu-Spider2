SELECT l.name AS lote,
       m.date_record,
       SUM(m.value) AS ingestao_diaria
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
WHERE l.name = 'Lote C'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-02-08'
GROUP BY l.name, m.date_record
ORDER BY m.date_record;