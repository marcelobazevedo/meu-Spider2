SELECT
  k.name_kpi AS indicador,
  AVG(m.value)::numeric AS media_valor
FROM public.measure m
JOIN public.kpi k ON k.id = m.id_kpi_mea
GROUP BY k.name_kpi
ORDER BY media_valor DESC
LIMIT 1;