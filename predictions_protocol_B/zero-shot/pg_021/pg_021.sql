SELECT m.id, m.id_kpi_mea, lote_id, farm_id, date_record, value
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
ORDER BY m.date_record DESC
LIMIT 10;