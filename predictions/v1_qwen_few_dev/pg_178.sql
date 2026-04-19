SELECT SUM(m.value) AS total_del
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE l.name = 'B'
  AND k.name_kpi = 'DEL'
  AND m.date_record >= '2026-02-01'
  AND m.date_record <= '2026-02-29';
