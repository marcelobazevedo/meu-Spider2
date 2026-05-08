SELECT
  l.name AS lote,
  COUNT(*) AS total_registros
FROM measure m
JOIN lote l ON l.id = m.lote_id
WHERE m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'
GROUP BY l.name
ORDER BY l.name;