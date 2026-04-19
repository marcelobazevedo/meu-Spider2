SELECT lote_name, avg_value
FROM public.v_lote_kpi_monthly
WHERE name_kpi IN ('Producao', 'pro')
  AND month_start = '2026-02-01'
GROUP BY lote_name
ORDER BY avg_value DESC
LIMIT 1;
