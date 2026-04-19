SELECT MAX(m1.value) - MAX(m2.value) AS variacao_absoluta_feed_cost
FROM public.measure m1
JOIN public.measure m2 ON m1.lote_id = m2.lote_id
JOIN public.kpi k ON k.id = m1.id_kpi_mea AND k.name_kpi = 'Feed Cost'
JOIN public.lote l ON l.id = m1.lote_id AND l.name = 'Lote B'
WHERE m1.date_record = '2026-02-01'
  AND m2.date_record = '2026-01-01';
