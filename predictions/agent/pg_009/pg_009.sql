SELECT l.name AS lote, m.date_record AS data, m.value AS valor
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE l.name = 'Lote E'
  AND k.name_kpi = 'faturamento'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01';