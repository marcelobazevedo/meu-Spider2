SELECT
    (v_lote_kpi_monthly.value - LAG(v_lote_kpi_monthly.value, 1) OVER (PARTITION BY v_lote_kpi_monthly.farm_id ORDER BY v_lote_kpi_monthly.month)) /
    LAG(v_lote_kpi_monthly.value, 1) OVER (PARTITION BY v_lote_kpi_monthly.farm_id ORDER BY v_lote_kpi_monthly.month) * 100 AS variacao_percentual
FROM
    public.v_lote_kpi_monthly
JOIN
    public.kpi ON v_lote_kpi_monthly.kpi_id = public.kpi.id
JOIN
    public.farm ON v_lote_kpi_monthly.farm_id = public.farm.id
WHERE
    public.kpi.name_kpi = 'DEL'
    AND public.farm.name = 'Parousia'
    AND v_lote_kpi_monthly.month IN ('2026-01', '2026-02')
