SELECT m.value, k.name_kpi, m.date_record
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
ORDER BY m.value DESC, m.date_record DESC
LIMIT 5;