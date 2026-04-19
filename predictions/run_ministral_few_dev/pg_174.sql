SELECT
    m1.value - m2.value AS variacao_absoluta_pro
FROM
    public.measure m1
JOIN
    public.measure m2 ON m1.lote_id = m2.lote_id
JOIN
    public.kpi k ON k.id = m1.id_kpi_mea AND k.name_kpi = 'pro'
WHERE
    m1.lote_id IN (SELECT id FROM public.lote WHERE name = 'Lote A')
    AND m1.date_record = '2026-02-01'
    AND m2.date_record = '2026-01-01'
    AND m1.id_kpi_mea = m2.id_kpi_mea;
