SELECT SUM(m.value) AS total_ingestao_lote_c_fev
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Aroeira'
  AND k.name_kpi = 'Ingestao'
  AND l.name = 'Lote C'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01';