SELECT SUM(m.value) AS total_production
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN farm f ON f.id = m.farm_id
WHERE k.name_kpi = 'Producao'
  AND f.name = 'Parousia'
  AND m.date_record >= DATE_TRUNC('year', '2026-01-01'::date)
  AND m.date_record < DATE_TRUNC('year', '2027-01-01'::date);