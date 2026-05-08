SELECT k.name_kpi, MAX(m.value) AS max_value
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
GROUP BY k.name_kpi
ORDER BY max_value DESC
LIMIT 1;