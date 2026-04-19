SELECT
    m1.value - m2.value AS variacao_absoluta_pro
FROM
    public.measure m1
JOIN
    public.measure m2 ON m2.lote_id = m1.lote_id AND m2.id_kpi_mea = m1.id_kpi_mea
JOIN
    public.lote l ON l.id = m1.lote_id
JOIN
    public.kpi k ON k.id = m1.id_kpi_mea
WHERE
    l.name = 'Lote C'
    AND k.name_kpi = 'pro'
    AND EXTRACT(MONTH FROM m1.date_record) = 2 AND EXTRACT(YEAR FROM m1.date_record) = 2026
    AND EXTRACT(MONTH FROM m2.date_record) = 1 AND EXTRACT(YEAR FROM m2.date_record) = 2026
ORDER BY
    m1.value - m2.value DESC
LIMIT 1;
