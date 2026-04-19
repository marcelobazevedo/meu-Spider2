SELECT MAX(value) FILTER (WHERE date_record = '2026-01-01') AS max_jan,
       MAX(value) FILTER (WHERE date_record = '2026-02-01') AS max_feb,
       MAX(value) FILTER (WHERE date_record = '2026-02-01') -
       MAX(value) FILTER (WHERE date_record = '2026-01-01') AS absolute_variation
FROM measure
JOIN kpi ON measure.id_kpi_mea = kpi.id
WHERE kpi.name_kpi = 'Feed Cost'
  AND lote_id IN (SELECT id FROM lote WHERE type = 'B')
