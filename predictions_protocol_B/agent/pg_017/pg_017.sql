SELECT m.id_kpi_mea, k.name_kpi, AVG(m.value) AS avg_value
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
GROUP BY m.id_kpi_mea, k.name_kpi
HAVING AVG(m.value) > 100
ORDER BY avg_value DESC;