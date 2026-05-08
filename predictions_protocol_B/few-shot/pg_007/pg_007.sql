SELECT DISTINCT ON (k.name_kpi)
  k.name_kpi AS indicador,
  m.date_record AS data,
  m.value AS valor
FROM public.measure m
JOIN public.kpi k ON k.id = m.id_kpi_mea
ORDER BY k.name_kpi, m.date_record DESC;