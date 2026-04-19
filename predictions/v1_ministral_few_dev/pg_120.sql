SELECT MIN(m.value) AS min_feed_cost
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE l.name LIKE 'Lote A'
  AND k.name_kpi = 'Feed Cost'
  AND EXTRACT(MONTH FROM m.date_record) = 1
  AND EXTRACT(YEAR FROM m.date_record) = 2026;
