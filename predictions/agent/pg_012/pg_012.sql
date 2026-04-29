SELECT SUM(src.valor) AS valor FROM (SELECT DISTINCT ON (l.id)
  l.name AS lote, m.value AS valor, m.date_record AS data
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'vaca_mastite'
ORDER BY l.id, m.date_record DESC) src;