SELECT
  k.name_kpi AS indicador,
  MAX(m.date_record) AS ultima_data_registro
FROM public.measure m
JOIN public.kpi k ON k.id = m.id_kpi_mea
GROUP BY k.name_kpi
ORDER BY k.name_kpi;