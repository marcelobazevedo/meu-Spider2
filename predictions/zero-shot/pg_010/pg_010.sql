SELECT MIN(m.value) AS min_faturamento
FROM measure m
JOIN lote l ON m.lote_id = l.id
WHERE l.name = 'E'
AND m.date_record >= DATE_TRUNC('month', '2026-02-01'::date)
AND m.date_record < DATE_TRUNC('month', '2026-03-01'::date)
AND k.name_kpi = 'preco_leite';