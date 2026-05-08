SELECT
  l.name AS lote,
  SUM(m.value) AS soma_total_valores
FROM measure m
JOIN lote l ON l.id = m.lote_id
GROUP BY l.name
ORDER BY l.name;