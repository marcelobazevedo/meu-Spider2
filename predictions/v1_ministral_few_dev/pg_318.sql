SELECT
    m1.value - m2.value AS variacao_absoluta_preco_leite
FROM
    public.v_lote_kpi_monthly m1
JOIN
    public.v_lote_kpi_monthly m2 ON m1.lote_id = m2.lote_id
JOIN
    public.lote l ON l.id = m1.lote_id
WHERE
    l.name = 'Lote A'
    AND m1.date_record = '2026-02-01'
    AND m2.date_record = '2026-01-01'
    AND m1.id_kpi_mea = (
        SELECT id FROM public.kpi
        WHERE name_kpi = 'preco_leite'
    )
    AND m2.id_kpi_mea = (
        SELECT id FROM public.kpi
        WHERE name_kpi = 'preco_leite'
    );
