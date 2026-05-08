SELECT COUNT(DISTINCT m.date_record) AS distinct_days_count
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea;