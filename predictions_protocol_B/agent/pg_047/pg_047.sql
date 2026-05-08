SELECT
  l.name AS lote,
  percentile_cont(0.5) WITHIN GROUP (ORDER BY m.value) AS mediana
FROM measure m
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'IoFC / litro'
GROUP BY l.name
ORDER BY l.name;