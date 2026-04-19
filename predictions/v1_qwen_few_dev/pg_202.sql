SELECT SUM(m.value) AS total_fat
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE l.name = 'B'
  AND k.name_kpi = 'fat'
  AND m.date_record >= '2
