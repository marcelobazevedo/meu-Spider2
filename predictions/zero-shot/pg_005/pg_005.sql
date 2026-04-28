SELECT AVG(m.value) AS media_producao
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE k.name_kpi = 'Producao'
  AND l.name = 'Lote A'
  AND m.date_record >= DATE_TRUNC('month', '2026-02-01'::date)
  AND m.date_record < DATE_TRUNC('month', '2026-03-01'::date);