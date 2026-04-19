SELECT AVG(m1.value) FILTER (WHERE EXTRACT(MONTH FROM m1.date_record) = 2 AND EXTRACT(YEAR FROM m1.date_record) = 2026) -
       AVG(m2.value) FILTER (WHERE EXTRACT(MONTH FROM m2.date_record) = 1 AND EXTRACT(YEAR FROM m2.date_record) = 2026) AS variacao_absoluta_media_del
FROM public.measure m1
JOIN public.measure m2 ON m1.lote_id = m2.lote_id
JOIN public.lote l ON l.id = m1.lote_id
WHERE l.name = 'Lote C'
  AND m1.id_kpi_mea = (SELECT id FROM public.kpi WHERE name_kpi = 'DEL')
  AND m2.id_kpi_mea = (SELECT id FROM public.kpi WHERE name_kpi = 'DEL');
