SELECT
  m.value AS valor,
  k.name_kpi AS indicador,
  m.date_record AS data
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'Marmitas'
ORDER BY m.value DESC
LIMIT 5;