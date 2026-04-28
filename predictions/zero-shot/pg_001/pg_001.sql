SELECT m.date_record, m.value
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE k.name_kpi = 'Producao'
  AND l.name = 'Lote A'
  AND m.date_record >= '2026-01-01'::date
  AND m.date_record < '2026-01-08'::date
ORDER BY m.date_record;