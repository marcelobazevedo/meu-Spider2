SELECT
    m1.date_record AS data_atual,
    m1.value AS valor_atual,
    m2.date_record AS data_anterior,
    m2.value AS valor_anterior,
    ABS(m1.value - m2.value) AS variacao_absoluta
FROM public.measure m1
JOIN public.measure m2 ON m1.lote_id = m2.lote_id AND m1.farm_id = m2.farm_id AND m1.id_kpi_mea = m2.id_kpi_mea
JOIN public.kpi k ON k.id = m1.id_kpi_mea
JOIN public.farm f ON f.id = m1.farm_id
JOIN public.lote l ON l.id = m1.lote_id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote E'
  AND k.name_kpi = 'Sobras'
  AND m1.date_record = (
      SELECT MAX(date_record)
      FROM public.measure
      WHERE farm_id = m1.farm_id AND lote_id = m1.lote_id AND id_kpi_mea = m1.id_kpi_mea
  )
  AND m2.date_record = (
      SELECT MAX(date_record)
      FROM public.measure
      WHERE farm_id = m1.farm_id AND lote_id = m1.lote_id AND id_kpi_mea = m1.id_kpi_mea AND date_record < m1.date_record
  )
ORDER BY m1.date_record DESC
LIMIT 1;
