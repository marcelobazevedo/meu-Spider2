SELECT
  k.name_kpi AS indicador,
  MAX(m.value) - MIN(m.value) AS amplitude
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
GROUP BY k.name_kpi
ORDER BY amplitude DESC
LIMIT 1;