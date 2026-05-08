SELECT COUNT(*) AS total_mastite_cases
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN farm f ON f.id = m.farm_id
WHERE k.name_kpi = 'vaca_mastite'
  AND f.name = 'Parousia'
  AND m.date_record >= DATE_TRUNC('month', CURRENT_DATE) - INTERVAL '1 month'
  AND m.date_record < DATE_TRUNC('month', CURRENT_DATE);