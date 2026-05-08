SELECT
  k.name_kpi AS indicador,
  MAX(m.value) AS maior_valor
FROM public.measure m
JOIN public.kpi k ON k.id = m.id_kpi_mea
GROUP BY k.name_kpi
ORDER BY maior_valor DESC
LIMIT 1;