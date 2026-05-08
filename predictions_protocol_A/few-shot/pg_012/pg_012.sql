SELECT
  COUNT(*) AS quantidade_casos_mastite
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'vaca_mastite'
  AND m.date_record >= DATE_TRUNC('month', CURRENT_DATE) - INTERVAL '1 month'
  AND m.date_record < DATE_TRUNC('month', CURRENT_DATE);