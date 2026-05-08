SELECT
  k.name_kpi AS metric,
  AVG(m.value) AS avg_value
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'IoFC / litro'
GROUP BY k.name_kpi ORDER BY 1;