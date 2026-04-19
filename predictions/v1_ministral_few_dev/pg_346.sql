SELECT
    m1.value - m2.value AS variacao_absoluta_vaca_mastite
FROM
    public.v_lote_kpi_monthly m1
JOIN
    public.v_lote_kpi_monthly m2 ON m1.lote_id = m2.lote_id
JOIN
    public.kpi k ON m1.id_kpi = k.id
WHERE
    k.name_kpi = 'vaca_mastite'
    AND m1.month = '2026-02'
    AND m2.month = '2026-01'
    AND m1.lote_id IN (
        SELECT id FROM public.lote WHERE name = 'B' OR name = 'Lote B'
    );
