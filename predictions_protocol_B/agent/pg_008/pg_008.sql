SELECT
  COUNT(DISTINCT m.date_record) AS dias_diferentes
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'DEL'
GROUP BY m.lote_id ORDER BY 1;