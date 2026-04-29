SELECT
  SUM(CASE WHEN l.name = 'Lote A' THEN m.value ELSE 0 END) -
  SUM(CASE WHEN l.name = 'Lote B' THEN m.value ELSE 0 END) AS diferenca_producao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01';