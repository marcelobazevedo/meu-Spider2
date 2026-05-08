SELECT
  k.name_kpi,
  percentile_cont(0.5) WITHIN GROUP (ORDER BY m.value) AS mediana_aproximada
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'IoFC / litro'
GROUP BY k.name_kpi;