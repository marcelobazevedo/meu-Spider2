SELECT k.name_kpi, MIN(m.value) AS min_value
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
GROUP BY k.name_kpi
ORDER BY min_value ASC
LIMIT 1;