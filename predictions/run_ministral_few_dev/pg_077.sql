SELECT ROUND(((feb.value - jan.value) / jan.value) * 100, 2) AS variation_percentage FROM (
  SELECT
  SUM(CASE WHEN m.date_record >= DATE '2026-01-01' AND m.date_record < DATE '2026-02-01' THEN m.value END) AS jan,
  SUM(CASE WHEN m.date_record >= DATE '2026-02-01' AND m.date_record < DATE '2026-03-01' THEN m.value END) AS feb
  FROM public.measure m
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  JOIN public.farm f ON f.id = m.farm_id
  WHERE k.name_kpi = 'Feed Cost' AND f.name = 'Parousia'
) sub;
