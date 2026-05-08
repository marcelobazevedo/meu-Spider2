SELECT AVG(m.value) AS valor_medio_por_lote
FROM measure m
JOIN lote l ON m.lote_id = l.id