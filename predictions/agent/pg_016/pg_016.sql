SELECT
  l.name AS lote,
  COUNT(*) AS quantidade
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
GROUP BY l.name
ORDER BY l.name;