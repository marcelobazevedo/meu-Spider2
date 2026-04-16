SELECT m1.date_record AS data_atual, m1.value AS valor_atual, m2.date_record AS data_anterior, m2.value AS valor_anterior, ABS(m1.value - m2.value) AS variacao_absoluta
FROM public.measure m1
JOIN public.measure m2 ON m1.lote_id = m2.lote_id AND m1.farm_id = m2.farm_id AND m1.id_kpi_mea = m2.id_kpi_mea
JOIN public.farm f ON f.id = m1.farm_id
JOIN public.lote l ON l.id = m1.lote_id
JOIN public.kpi k ON k.id = m1.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote B'
  AND k.name_kpi = 'Feed Cost'
ORDER BY m1.date_record DESC
LIMIT 1 OFFSET 1, m1.date_record DESC, m2.date_record DESC LIMIT 1 OFFSET 1;
