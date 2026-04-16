SELECT ROUND(((avg_feb - avg_jan) / NULLIF(avg_jan, 0)) * 100, 2) AS percentual_variacao
FROM (
  SELECT
  AVG(CASE WHEN m.date_record >= DATE '2026-01-01' AND m.date_record < DATE '2026-02-01' THEN m.value END) AS avg_jan,
  AVG(CASE WHEN m.date_record >= DATE '2026-02-01' AND m.date_record < DATE '2026-03-01' THEN m.value END) AS avg_feb
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  WHERE f.name = 'Parousia'
    AND k.name_kpi = 'DEL'
) sub;
