SELECT
  l.name AS lote,
  MIN(m.date_record) AS primeiro_dia_registro
FROM measure m
JOIN lote l ON l.id = m.lote_id
GROUP BY l.name
ORDER BY l.name;