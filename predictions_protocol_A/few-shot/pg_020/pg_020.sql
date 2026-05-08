SELECT
  AVG(m.value) AS preco_medio_leite
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote D'
  AND k.name_kpi = 'preco_leite'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01';