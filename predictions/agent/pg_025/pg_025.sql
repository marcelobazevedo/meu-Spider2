SELECT DISTINCT ON (k.name_kpi)
  k.name_kpi AS indicador_complementar,
  m.value,
  m.date_record
FROM public.measure m
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi IN ('Indicador Complementar 1', 'Indicador Complementar 2')
ORDER BY k.name_kpi, m.date_record DESC;