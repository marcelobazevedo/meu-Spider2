SELECT
  SUM(m.value) AS producao_total
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND EXTRACT(YEAR FROM m.date_record) = 2026;