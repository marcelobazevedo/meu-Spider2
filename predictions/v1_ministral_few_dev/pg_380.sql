SELECT
    m1.value - m2.value AS variacao_absoluta_vaca_mastite
FROM
    public.v_lote_kpi_monthly m1
JOIN
    public.v_lote_kpi_monthly m2 ON m2.lote_id = m1.lote_id
JOIN
    public.lote l ON l.id = m1.lote_id
WHERE
    l.name = 'Lote C'
    AND m1.name_kpi = 'vaca_mastite'
    AND m1.month = '2026-02'
    AND m2.name_kpi = 'vaca_mastite'
    AND m2.month = '2026-01'
    AND m1.value = (
        SELECT MIN(value)
        FROM public.v_lote_kpi_monthly
        WHERE lote_id = m1.lote_id
            AND name_kpi = 'vaca_mastite'
            AND month = '2026-02'
    )
    AND m2.value = (
        SELECT MIN(value)
        FROM public.v_lote_kpi_monthly
        WHERE lote_id = m2.lote_id
            AND name_kpi = 'vaca_mastite'
            AND month = '2026-01'
    );
