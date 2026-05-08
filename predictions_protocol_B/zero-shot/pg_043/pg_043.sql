SELECT l.id, l.name
FROM lote l
LEFT JOIN measure m ON l.id = m.lote_id AND m.value = 0
WHERE m.id IS NULL;