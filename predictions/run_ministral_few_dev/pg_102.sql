SELECT ROUND(SUM(m.value)::numeric, 4) AS Producao
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE l.name = 'Lote A'
  AND k.name_kpi IN ('Producao', 'pro')
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01';
