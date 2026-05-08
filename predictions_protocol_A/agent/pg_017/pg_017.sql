SELECT
  AVG(m.value) AS margem_lucro_media
FROM measure m
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE l.name = 'Lote A'
  AND k.name_kpi LIKE 'iofc_litro_%'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-04-01';