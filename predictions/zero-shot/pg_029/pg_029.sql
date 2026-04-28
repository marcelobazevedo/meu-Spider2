SELECT AVG(m.value) AS media_producao
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'Producao'
  AND m.date_record >= DATE_TRUNC('month', '2026-02-01'::date)
  AND m.date_record < DATE_TRUNC('month', '2026-03-01'::date);