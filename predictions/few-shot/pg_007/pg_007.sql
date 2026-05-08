SELECT
  k.name_kpi AS indicador,
  m.date_record AS data,
  m.value AS valor
FROM public.measure m
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE m.date_record = (
  SELECT MAX(m2.date_record)
  FROM public.measure m2
  JOIN public.kpi k2 ON k2.id = m2.id_kpi_mea
  WHERE k2.name_kpi = k.name_kpi
)
ORDER BY k.name_kpi;