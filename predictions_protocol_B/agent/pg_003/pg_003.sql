SELECT 
  k.name_kpi AS indicador,
  COUNT(m.id) AS quantidade_registros
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
GROUP BY k.name_kpi
ORDER BY k.name_kpi;