SELECT
  k.name_kpi AS indicador,
  m.value AS valor
FROM public.measure m
JOIN public.kpi k ON k.id = m.id_kpi_mea
ORDER BY m.value ASC
LIMIT 1;