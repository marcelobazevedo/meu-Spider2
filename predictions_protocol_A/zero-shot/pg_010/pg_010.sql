SELECT SUM(m.value) AS total_consumo_marmitas
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
JOIN farm f ON f.id = m.farm_id
WHERE k.name_kpi = 'Marmitas'
  AND f.name = 'Parousia'
  AND l.name = 'C'
  AND m.date_record >= DATE_TRUNC('month', '2026-01-01'::date)::date
  AND m.date_record < DATE_TRUNC('month', '2026-03-01'::date)::date;