SELECT
    m1.value - m2.value AS variacao_absoluta_pro
FROM
    public.v_lote_kpi_monthly m1
JOIN
    public.v_lote_kpi_monthly m2 ON m1.lote_id = m2.lote_id AND m1.kpi_id = m2.kpi_id
JOIN
    public.kpi k ON k.id = m1.kpi_id
WHERE
    m1.lote_id IN (SELECT id FROM public.lote WHERE name = 'B')
    AND k.name_kpi = 'pro'
    AND m1.date_record = '2026-02-01'
    AND m2.date_record = '2026-01-01';
