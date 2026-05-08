SELECT
  k.name_kpi AS indicador,
  COUNT(*) AS total_registros
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'
GROUP BY k.name_kpi
ORDER BY k.name_kpi;