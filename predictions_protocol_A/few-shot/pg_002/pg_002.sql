SELECT
  SUM(m.value) AS producao_total
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-02-01';