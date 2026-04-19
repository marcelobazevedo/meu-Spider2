SELECT AVG(m1.value)::numeric - AVG(m2.value)::numeric AS variacao_absoluta_media_producao
FROM public.measure m1
JOIN public.measure m2 ON m2.lote_id = m1.lote_id
JOIN public.kpi k ON k.id = m1.id_kpi_mea
WHERE m1.lote_id IN (SELECT id FROM public.lote WHERE name = 'Lote D')
  AND k.name_kpi IN ('Producao', 'pro')
  AND m1.date_record >= DATE '2026-02-01'
  AND m1.date_record < DATE '2026-03-01'
  AND m2.date_record >= DATE '2026-01-01'
  AND m2.date_record < DATE '2026-02-01';
