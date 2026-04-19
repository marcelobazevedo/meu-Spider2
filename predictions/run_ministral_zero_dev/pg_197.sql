SELECT MAX(value) FILTER (WHERE date_record = '2026-01-01') AS max_consumo_janeiro,
       MAX(value) FILTER (WHERE date_record = '2026-02-01') AS max_consumo_fevereiro,
       MAX(value) FILTER (WHERE date_record = '2026-02-01') -
       MAX(value) FILTER (WHERE date_record = '2026-01-01') AS variacao_absoluta
FROM public.measure
JOIN public.kpi ON public.measure.id_kpi_mea = public.kpi.id
WHERE public.kpi.name_kpi = 'Consumo'
  AND public.measure.lote_id IN (
      SELECT id FROM public.lote WHERE name = 'B' OR name = 'Lote B'
  )
