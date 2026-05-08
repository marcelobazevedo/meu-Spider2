SELECT
  measure.date_record,
  COUNT(*) AS num_records
FROM measure JOIN kpi ON kpi.id = measure.id_kpi_mea
WHERE kpi.name_kpi = 'Animais'
GROUP BY measure.date_record
ORDER BY num_records ASC
LIMIT 1;