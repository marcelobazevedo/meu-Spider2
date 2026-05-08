SELECT DISTINCT
  k.name_kpi AS indicador
FROM public.measure m
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE m.date_record = (
  SELECT MAX(m2.date_record)
  FROM public.measure m2
)
ORDER BY k.name_kpi;