SELECT l.name AS lote_name, ROUND((feb - jan)::numeric, 4) AS delta_value
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi IN ('Producao', 'pro')
GROUP BY l.name
HAVING
  SUM(CASE WHEN m.date_record >= DATE '2026-01-01' AND m.date_record < DATE '2026-02-01' THEN m.value END) IS NOT NULL
  AND SUM(CASE WHEN m.date_record >= DATE '2026-02-01' AND m.date_record < DATE '2026-03-01' THEN m.value END) IS NOT NULL
WITH jan AS (
  SELECT lote_id, SUM(value) AS jan_value
  FROM public.measure m
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  WHERE k.name_kpi IN ('Producao', 'pro')
    AND m.date_record >= DATE '2026-01-01'
    AND m.date_record < DATE '2026-02-01'
  GROUP BY lote_id
), feb AS (
  SELECT lote_id, SUM(value) AS feb_value
  FROM public.measure m
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  WHERE k.name_kpi IN ('Producao', 'pro')
    AND m.date_record >= DATE '2026-02-01'
    AND m.date_record < DATE '2026-03
