SELECT
  k.name_kpi AS indicador,
  MIN(m.date_record) AS primeiro_dia_registro
FROM public.measure m
JOIN public.kpi k ON k.id = m.id_kpi_mea
GROUP BY k.name_kpi
ORDER BY k.name_kpi;