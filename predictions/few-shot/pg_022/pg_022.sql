SELECT
  k.name_kpi AS indicador,
  PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY m.value) AS mediana
FROM public.measure m
JOIN public.kpi k ON k.id = m.id_kpi_mea
GROUP BY k.name_kpi
ORDER BY k.name_kpi;