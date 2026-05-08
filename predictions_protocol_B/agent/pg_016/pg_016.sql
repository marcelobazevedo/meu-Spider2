SELECT 
  k.name_kpi,
  COUNT(m.id) AS count_records
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
GROUP BY 
  k.name_kpi
HAVING 
  COUNT(m.id) > 50 ORDER BY 1;