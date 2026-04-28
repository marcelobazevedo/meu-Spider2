SELECT SUM(m.value) AS total_producao
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'Producao'
  AND DATE_TRUNC('month', m.date_record)::date >= '2026-02-01'
  AND DATE_TRUNC('month', m.date_record)::date < '2026-03-01';