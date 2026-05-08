SELECT k.name_kpi, m.value
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
ORDER BY m.value DESC
LIMIT 1;