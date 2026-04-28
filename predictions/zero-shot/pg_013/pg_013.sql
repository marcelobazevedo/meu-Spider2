SELECT AVG(m.value) AS media_ingestao
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'Feed Efficiency'
  AND DATE_TRUNC('month', m.date_record)::date >= '2026-02-01'
  AND DATE_TRUNC('month', m.date_record)::date < '2026-03-01';