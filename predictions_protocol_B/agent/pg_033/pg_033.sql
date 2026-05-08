SELECT 
  l.name AS lote,
  COUNT(DISTINCT m.date_record) AS dias_diferentes
FROM measure m
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'DEL'
GROUP BY l.name
ORDER BY l.name;