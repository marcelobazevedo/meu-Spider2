SELECT
  SUM(m.value) AS total_marmitas
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote C'
  AND k.name_kpi = 'Marmitas'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-03-01';