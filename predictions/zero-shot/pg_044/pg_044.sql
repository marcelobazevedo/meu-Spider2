SELECT DISTINCT ON (l.id)
    l.name AS lote,
    m.date_record::date AS primeiro_dia_com_registro
FROM measure m
JOIN lote l ON m.lote_id = l.id
ORDER BY l.id, m.date_record;