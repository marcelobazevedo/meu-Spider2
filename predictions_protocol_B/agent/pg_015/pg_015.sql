SELECT
  k.name_kpi,
  MAX(m.value) AS max_value,
  MIN(m.value) AS min_value
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'IoFC / litro'
GROUP BY k.name_kpi ORDER BY 1;