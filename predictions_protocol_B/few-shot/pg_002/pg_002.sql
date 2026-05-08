SELECT
  k.name_kpi AS indicador,
  MIN(m.value) AS menor_valor
FROM public.measure m
JOIN public.kpi k ON k.id = m.id_kpi_mea
GROUP BY k.name_kpi
ORDER BY menor_valor ASC
LIMIT 1;