SELECT AVG(m1.value) FILTER (WHERE EXTRACT(MONTH FROM m1.date_record) = 1 AND EXTRACT(YEAR FROM m1.date_record) = 2026) AS media_janeiro,
       AVG(m2.value) FILTER (WHERE EXTRACT(MONTH FROM m2.date_record) = 2 AND EXTRACT(YEAR FROM m2.date_record) = 2026) AS media_fevereiro,
       ABS(AVG(m2.value) - AVG(m1.value)) AS variacao_absoluta
FROM public.measure m1
JOIN public.measure m2 ON m1.lote_id = m2.lote_id AND m1.farm_id = m2.farm_id
JOIN public.kpi k ON k.id = m1.id_kpi_mea AND k.name_kpi = 'DEL'
WHERE m1.lote_id IN (SELECT id FROM public.lote WHERE name = 'Lote D')
  AND m2.lote_id IN (SELECT id FROM public.lote WHERE name = 'Lote D')
  AND EXTRACT(MONTH FROM m1.date_record) = 1 AND EXTRACT(YEAR FROM m1.date_record) = 2026
  AND EXTRACT(MONTH FROM m2.date_record) = 2 AND EXTRACT(YEAR FROM m2.date_record) = 2026;
