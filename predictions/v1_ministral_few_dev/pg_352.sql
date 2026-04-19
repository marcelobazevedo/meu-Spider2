SELECT
    m1.value - m2.value AS variacao_absoluta_minimo_preco_leite
FROM
    public.measure m1
JOIN
    public.measure m2 ON m2.lote_id = m1.lote_id
JOIN
    public.kpi k1 ON k1.id = m1.id_kpi_mea
JOIN
    public.kpi k2 ON k2.id = m2.id_kpi_mea
JOIN
    public.lote l ON l.id = m1.lote_id
WHERE
    l.name = 'Lote B'
    AND k1.name_kpi = 'preco_leite'
    AND k2.name_kpi = 'preco_leite'
    AND EXTRACT(MONTH FROM m1.date_record) = 2
    AND EXTRACT(YEAR FROM m1.date_record) = 2026
    AND EXTRACT(MONTH FROM m2.date_record) = 1
    AND EXTRACT(YEAR FROM m2.date_record) = 2026
GROUP BY
    m1.lote_id, m1.value, m2.value
HAVING
    m1.value = MIN(m1.value)
    AND m2.value = MIN(m2.value);
