SELECT
  k.name_kpi AS indicador,
  MAX(m.value) AS valor_maximo,
  MIN(m.value) AS valor_minimo
FROM public.measure m
JOIN public.kpi k ON k.id = m.id_kpi_mea
GROUP BY k.name_kpi
ORDER BY k.name_kpi;