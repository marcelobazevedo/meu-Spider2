SELECT AVG(m.value) AS preco_medio_leite
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
JOIN lote l ON l.id = m.lote_id
WHERE k.name_kpi = 'preco_leite'
  AND l.name = 'D'
  AND m.date_record >= DATE_TRUNC('month', '2026-02-01'::date)::date
  AND m.date_record < DATE_TRUNC('month', '2026-03-01'::date)::date;