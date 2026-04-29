SELECT SUM(m.value) AS total_vaca_mastite
FROM (
    SELECT DISTINCT ON (l.id) m.lote_id, m.value
    FROM measure m
    JOIN lote l ON m.lote_id = l.id
    JOIN farm f ON m.farm_id = f.id
    WHERE f.name = 'Parousia' AND k.name_kpi = 'vaca_mastite'
    ORDER BY l.id, m.date_record DESC
) AS recent_measure;