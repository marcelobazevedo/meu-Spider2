SELECT k.name_kpi, SUM(m.value) AS total_value
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
GROUP BY k.name_kpi;