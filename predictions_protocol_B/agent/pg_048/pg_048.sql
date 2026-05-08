SELECT
  l.name AS lote,
  MAX(m.value) - MIN(m.value) AS amplitude
FROM measure m
JOIN lote l ON l.id = m.lote_id
GROUP BY l.name
ORDER BY amplitude DESC
LIMIT 1;