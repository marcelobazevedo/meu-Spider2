BEGIN;

DROP VIEW IF EXISTS public.v_syn_simple_complementar_daily;
DROP VIEW IF EXISTS public.v_syn_simple_measure_daily;
DROP VIEW IF EXISTS public.v_syn_quality_enriched;
DROP VIEW IF EXISTS public.v_syn_top_values_kpi;
DROP VIEW IF EXISTS public.v_syn_monthly_kpi_by_lote;
DROP VIEW IF EXISTS public.v_syn_latest_kpi_by_lote;

COMMIT;
