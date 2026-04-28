SELECT m.date_record, m.value
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE k.name_kpi = 'Consumo Medio'
  AND l.name = 'E'
  AND m.date_record >= '2026-02-01'::date
  AND m.date_record < '2026-02-08'::date
ORDER BY m.date_record;