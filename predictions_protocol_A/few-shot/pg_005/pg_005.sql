SELECT
  l.name AS lote,
  m.date_record AS data,
  m.value AS valor_roi
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'roi'
  AND m.date_record >= DATE '2026-05-01'
  AND m.date_record < DATE '2026-06-01'
ORDER BY m.value ASC, m.date_record DESC
LIMIT 1;