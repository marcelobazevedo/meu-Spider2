SELECT ROUND(((feb_avg - jan_avg) / jan_avg) * 100, 2) AS percentual_variacao
FROM (
  SELECT
  AVG(CASE WHEN m.date_record >= DATE '2026-01-01' AND m.date_record < DATE '2026-02-01' THEN m.value END) AS jan_avg,
  AVG(CASE WHEN m.date_record >= DATE '2026-02-01' AND m.date_record < DATE '2026-03-01' THEN m.value END) AS feb_avg
  FROM public.measure m
  JOIN public.farm f ON f.id = m.farm_id
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  WHERE f.name = 'Parousia'
    AND k.name_kpi = 'DEL'
) sub;
