SELECT avg_value
FROM public.v_lote_kpi_monthly
WHERE lote_name = 'Lote A'
  AND name_kpi IN ('Producao', 'pro')
  AND month_start = '2026-02-01';
