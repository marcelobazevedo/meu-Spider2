SELECT
    m1.value - m2.value AS variacao_absoluta_vaca_mastite
FROM
    public.measure m1
JOIN
    public.measure m2 ON m2.lote_id = m1.lote_id AND m2.id_kpi_mea = m1.id_kpi_mea
JOIN
    public.lote l ON l.id = m1.lote_id
JOIN
    public.kpi k ON k.id = m1.id_kpi_mea
WHERE
    l.name = 'Lote A'
    AND k.name_kpi = 'vaca_mastite'
    AND m1.date_record = '2026-02-01'
    AND m2.date_record = '2026-01-01'
ORDER BY
    m1.value - m2.value DESC
LIMIT 1;
