SELECT
  m.date_record AS data,
  COUNT(*) AS num_registros
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'Animais'
GROUP BY m.date_record
ORDER BY num_registros DESC
LIMIT 1;