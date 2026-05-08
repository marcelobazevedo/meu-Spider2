SELECT DISTINCT l.id AS lote_id
FROM lote l
JOIN measure m ON l.id = m.lote_id
WHERE m.value <> 0
  AND l.id NOT IN (
    SELECT DISTINCT l2.id
    FROM lote l2
    JOIN measure m2 ON l2.id = m2.lote_id
    WHERE m2.value = 0
  )