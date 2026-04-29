SELECT SUM(m.value) AS production_total
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN farm f ON f.id = m.farm_id
WHERE k.name_kpi = 'Producao'
  AND f.name = 'Parousia'
  AND DATE_TRUNC('month', m.date_record) >= '2026-02-01'::date
  AND DATE_TRUNC('month', m.date_record) < '2026-03-01'::date;