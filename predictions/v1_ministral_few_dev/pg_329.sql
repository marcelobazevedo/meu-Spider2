SELECT AVG(m.value) FILTER (WHERE EXTRACT(MONTH FROM m.date_record) = 1 AND EXTRACT(YEAR FROM m.date_record) = 2026) AS media_janeiro,
       AVG(m.value) FILTER (WHERE EXTRACT(MONTH FROM m.date_record) = 2 AND EXTRACT(YEAR FROM m.date_record) = 2026) AS media_fevereiro,
       ABS(AVG(m.value) FILTER (WHERE EXTRACT(MONTH FROM m.date_record) = 2 AND EXTRACT(YEAR FROM m.date_record) = 2026) -
           AVG(m.value) FILTER (WHERE EXTRACT(MONTH FROM m.date_record) = 1 AND EXTRACT(YEAR FROM m.date_record) = 2026)) AS variacao_absoluta
FROM public.measure m
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'Feed Cost'
  AND m.lote_id IN (SELECT id FROM public.lote WHERE name = 'Lote B');
