SELECT AVG(m.value) FILTER (WHERE EXTRACT(MONTH FROM m.date_record) = 1 AND EXTRACT(YEAR FROM m.date_record) = 2026) AS media_janeiro,
       AVG(m.value) FILTER (WHERE EXTRACT(MONTH FROM m.date_record) = 2 AND EXTRACT(YEAR FROM m.date_record) = 2026) AS media_fevereiro,
       ABS(AVG(m.value) FILTER (WHERE EXTRACT(MONTH FROM m.date_record) = 2 AND EXTRACT(YEAR FROM m.date_record) = 2026) -
           AVG(m.value) FILTER (WHERE EXTRACT(MONTH FROM m.date_record) = 1 AND EXTRACT(YEAR FROM m.date_record) = 2026)) AS variacao_absoluta
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE l.name = 'Lote B'
  AND k.name_kpi = 'DEL'
  AND EXTRACT(YEAR FROM m.date_record) = 2026
GROUP BY l.id;
