SELECT MIN(m.value) AS menor_valor_faturamento
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE l.name = 'Lote E'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01';