SELECT SUM(value) AS Producao
FROM public.measure
JOIN public.lote ON measure.lote_id = lote.id
WHERE lote.type = 'A'
  AND EXTRACT(YEAR FROM measure.date_record) = 2026
  AND EXTRACT(MONTH FROM measure.date_record) = 1
  AND measure.id_kpi_mea IN (
      SELECT id FROM public.kpi
      WHERE name_kpi IN ('Producao', 'pro')
  );
