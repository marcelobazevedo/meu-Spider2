SELECT
  k.name_kpi AS indicador,
  COUNT(*) AS quantidade
FROM public.measure m
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE EXTRACT(YEAR FROM m.date_record) = 2026
GROUP BY k.name_kpi
ORDER BY k.name_kpi;