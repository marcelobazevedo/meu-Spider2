SELECT
  k.name_kpi,
  SUM(m.value) AS soma_total_valores
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
GROUP BY k.name_kpi
ORDER BY k.name_kpi;