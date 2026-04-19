SELECT MAX(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 1 THEN m.value ELSE NULL END) AS max_preco_leite_janeiro,
       MAX(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 2 THEN m.value ELSE NULL END) AS max_preco_leite_fevereiro,
       MAX(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 2 THEN m.value ELSE NULL END) -
       MAX(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 1 THEN m.value ELSE NULL END) AS variacao_absoluta
FROM public.measure m
JOIN public.kpi k ON m.id_kpi_mea = k.id
JOIN public.lote l ON m.lote_id = l.id
WHERE l.name = 'Lote A'
  AND k.name_kpi IN ('fat', 'pro')
  AND EXTRACT(YEAR FROM m.date_record) = 2026
  AND EXTRACT(MONTH FROM m.date_record) IN (1, 2)
GROUP BY l.id
ORDER BY l.id;
