SELECT ABS(m1.value - m2.value) AS variacao_absoluta_vaca_mastite
FROM public.measure m1
JOIN public.measure m2 ON m1.lote_id = m2.lote_id
JOIN public.kpi k1 ON k1.id = m1.id_kpi_mea AND k1.name_kpi = 'vaca_mastite'
JOIN public.kpi k2 ON k2.id = m2.id_kpi_mea AND k2.name_kpi = 'vaca_mastite'
JOIN public.lote l ON l.id = m1.lote_id AND l.name = 'Lote A'
WHERE m1.date_record = '2026-02-01'
  AND m2.date_record = '2026-01-01';
