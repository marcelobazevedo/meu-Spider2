SELECT
  l.name AS lote,
  DATE_TRUNC('month', m.date_record)::date AS mes,
  SUM(m.value) AS soma_producao
FROM measure m
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name, mes
ORDER BY mes;