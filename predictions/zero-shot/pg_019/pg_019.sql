WITH recent_measure AS (
    SELECT DISTINCT ON (l.id) l.id AS lote_id, m.value AS volume_produzido, m.date_record
    FROM measure m
    JOIN kpi k ON k.id = m.id_kpi_mea
    JOIN lote l ON l.id = m.lote_id
    WHERE k.name_kpi = 'Producao'
    ORDER BY l.id, m.date_record DESC
)
SELECT lote_id
FROM recent_measure
WHERE volume_produzido > 2400;