SELECT MAX(m1.value) FILTER (WHERE EXTRACT(MONTH FROM m1.date_record) = 2 AND EXTRACT(YEAR FROM m1.date_record) = 2026) -
       MAX(m2.value) FILTER (WHERE EXTRACT(MONTH FROM m2.date_record) = 1 AND EXTRACT(YEAR FROM m2.date_record) = 2026)
FROM public.measure m1
JOIN public.measure m2 ON m1.lote_id = m2.lote_id AND m1.id_kpi_mea = m2.id_kpi_mea
JOIN public.kpi k ON k.id = m1.id_kpi_mea
WHERE k.name_kpi = 'DEL'
  AND m1.lote_id IN (SELECT id FROM public.lote WHERE name = 'Lote A')
  AND m2.lote_id IN (SELECT id FROM public.lote WHERE name = 'Lote A');
