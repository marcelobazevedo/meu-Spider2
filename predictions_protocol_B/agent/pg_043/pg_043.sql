SELECT DISTINCT l.name AS lote_name
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE k.name_kpi = 'IoFC / litro'
  AND m.value != 0;