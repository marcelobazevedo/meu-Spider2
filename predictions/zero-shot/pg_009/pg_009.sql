SELECT MAX(m.value) AS max_faturamento
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE k.name_kpi = 'preco_leite'
  AND l.name = 'E'
  AND DATE_TRUNC('month', m.date_record) >= '2026-02-01'::date
  AND DATE_TRUNC('month', m.date_record) < '2026-03-01'::date;