SELECT MAX(m1.value) FILTER (WHERE EXTRACT(MONTH FROM m1.date_record) = 2 AND EXTRACT(YEAR FROM m1.date_record) = 2026) -
       MAX(m2.value) FILTER (WHERE EXTRACT(MONTH FROM m2.date_record) = 1 AND EXTRACT(YEAR FROM m2.date_record) = 2026)
FROM public.measure m1
JOIN public.measure m2 ON m1.lote_id = m2.lote_id
JOIN public.lote l ON l.id = m1.lote_id
JOIN public.kpi k ON k.id = m1.id_kpi_mea
WHERE l.name = 'Lote A'
  AND k.name_kpi = 'pro';
