SELECT ROUND((feb_avg - jan_avg)::numeric, 4) AS absolute_variation
FROM (
  SELECT
    AVG(CASE WHEN month_start >= DATE '2026-01-01' AND month_start < DATE '2026-02-01' THEN avg_value END) AS jan_avg,
    AVG(CASE WHEN month_start >= DATE '2026-02-01' AND month_start < DATE '2026-03-01' THEN avg_value END) AS feb_avg
  FROM public.v_lote_kpi_monthly
  WHERE lote_name = 'Lote D'
    AND name_kpi = 'DEL'
) sub;
