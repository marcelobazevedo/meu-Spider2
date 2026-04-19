SELECT
    m1.value - m2.value AS variacao_absoluta_feed_cost
FROM
    public.v_lote_kpi_monthly m1
JOIN
    public.v_lote_kpi_monthly m2 ON m1.lote_id = m2.lote_id
JOIN
    public.lote l ON l.id = m1.lote_id
WHERE
    l.name = 'Lote N'
    AND m1.name_kpi = 'Feed Cost'
    AND m1.month = '2026-02'
    AND m2.name_kpi = 'Feed Cost'
    AND m2.month = '2026-01';
