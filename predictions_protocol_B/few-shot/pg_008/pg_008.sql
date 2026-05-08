SELECT
  k.name_kpi AS indicador,
  COUNT(DISTINCT m.date_record) AS quantidade_dias
FROM public.measure m
JOIN public.kpi k ON k.id = m.id_kpi_mea
GROUP BY k.name_kpi
ORDER BY k.name_kpi;