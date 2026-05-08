SELECT
  AVG(m.value) AS preco_medio
FROM measure m
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE l.name = 'Lote D'
  AND k.name_kpi = 'preco_leite'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01';