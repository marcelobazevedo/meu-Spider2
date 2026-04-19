SELECT lote_name, avg_value FROM public.v_lote_kpi_monthly WHERE month_start = DATE '2026-02-01' AND name_kpi = 'Producao' ORDER BY avg_value DESC, lote_name LIMIT 1;
