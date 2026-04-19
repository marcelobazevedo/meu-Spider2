SELECT
    (avg_value) FILTER (WHERE month_start = '2026-02-01') -
    (avg_value) FILTER (WHERE month_start = '2026-01-01') AS avg_value
FROM
    public.v_lote_kpi_monthly
WHERE
    lote_name = 'Lote C'
    AND name_kpi = 'DEL';
