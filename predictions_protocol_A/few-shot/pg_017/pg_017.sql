SELECT
  AVG(m.value) AS margem_lucro_media
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote A'
  AND k.name_kpi = 'iofc_litro_%'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-04-01';