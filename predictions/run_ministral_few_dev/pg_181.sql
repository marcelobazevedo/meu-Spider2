SELECT MAX(m.value) FILTER (WHERE EXTRACT(MONTH FROM m.date_record) = 1 AND EXTRACT(YEAR FROM m.date_record) = 2026) AS max_preco_janeiro,
       MAX(m.value) FILTER (WHERE EXTRACT(MONTH FROM m.date_record) = 2 AND EXTRACT(YEAR FROM m.date_record) = 2026) AS max_preco_fevereiro,
       ABS(MAX(m.value) FILTER (WHERE EXTRACT(MONTH FROM m.date_record) = 2 AND EXTRACT(YEAR FROM m.date_record) = 2026) -
           MAX(m.value) FILTER (WHERE EXTRACT(MONTH FROM m.date_record) = 1 AND EXTRACT(YEAR FROM m.date_record) = 2026)) AS variacao_absoluta
FROM public.measure m
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE m.lote_id IN (SELECT id FROM public.lote WHERE name = 'Lote A')
  AND k.name_kpi = 'preco_leite';
