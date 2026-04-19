SELECT AVG(m.value) FILTER (WHERE EXTRACT(MONTH FROM m.date_record) = 1 AND EXTRACT(YEAR FROM m.date_record) = 2026) -
       AVG(m.value) FILTER (WHERE EXTRACT(MONTH FROM m.date_record) = 2 AND EXTRACT(YEAR FROM m.date_record) = 2026)
FROM public.measure m
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE m.lote_id IN (SELECT id FROM public.lote WHERE name = 'Lote B')
  AND k.name_kpi = 'fat';
