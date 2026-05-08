SELECT DISTINCT
  k.name_kpi AS indicador
FROM public.measure m
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi NOT IN (
  SELECT DISTINCT k2.name_kpi
  FROM public.measure m2
  JOIN public.kpi k2 ON k2.id = m2.id_kpi_mea
  WHERE m2.value = 0
)
ORDER BY k.name_kpi;