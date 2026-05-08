SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.date_record AS data,
  m.value AS valor
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote D'
  AND k.name_kpi = 'DEL'
ORDER BY l.id, m.date_record DESC;