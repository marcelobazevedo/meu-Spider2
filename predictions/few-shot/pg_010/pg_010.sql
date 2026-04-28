SELECT MIN(m.value) AS menor_faturamento_leite_lote_e
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Aroeira'
  AND k.name_kpi = 'Faturamento com Leite'
  AND l.name = 'Lote E'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01';