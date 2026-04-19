SELECT
    m1.value - m2.value AS variacao_absoluta_feed_cost_minimo
FROM public.measure m1
JOIN public.measure m2 ON m2.lote_id = m1.lote_id
JOIN public.kpi k ON k.id = m1.id_kpi_mea AND k.name_kpi = 'Feed Cost'
JOIN public.lote l ON l.id = m1.lote_id AND l.type = 'B'
WHERE m1.date_record = '2026-02-01'
  AND m2.date_record = '2026-01-01'
  AND m1.value = (
      SELECT MIN(value)
      FROM public.measure
      WHERE lote_id = m1.lote_id
        AND id_kpi_mea = k.id
        AND date_record = '2026-02-01'
  )
  AND m2.value = (
      SELECT MIN(value)
      FROM public.measure
      WHERE lote_id = m2.lote_id
        AND id_kpi_mea = k.id
        AND date_record = '2026-01-01'
  );
