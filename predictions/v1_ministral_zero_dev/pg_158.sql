SELECT SUM(value) AS preco_leite
FROM public.measure
JOIN public.kpi ON measure.id_kpi_mea = kpi.id
JOIN public.lote ON measure.lote_id = lote.id
WHERE kpi.name_kpi = 'preco'
  AND lote.name = 'A'
  AND EXTRACT(MONTH FROM measure.date_record) = 1
  AND EXTRACT(YEAR FROM measure.date_record) = 2026;
