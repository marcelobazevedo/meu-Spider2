SELECT 
  f.name AS fazenda, 
  l.name AS lote, 
  COUNT(*) AS quantos_registros
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'Producao'
GROUP BY f.name, l.name
ORDER BY f.name, l.name;