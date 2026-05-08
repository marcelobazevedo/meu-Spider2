SELECT
  l.name AS lote,
  m.date_record AS data,
  m.value AS valor
FROM measure m
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'IoFC / litro'
ORDER BY m.value DESC, m.date_record DESC
LIMIT 1;