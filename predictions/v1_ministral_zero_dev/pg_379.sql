SELECT
    MAX(CASE WHEN EXTRACT(MONTH FROM m1.date_record) = 1 THEN m1.value ELSE NULL END) AS max_janeiro,
    MAX(CASE WHEN EXTRACT(MONTH FROM m2.date_record) = 2 THEN m2.value ELSE NULL END) AS max_fevereiro,
    MAX(CASE WHEN EXTRACT(MONTH FROM m2.date_record) = 2 THEN m2.value ELSE NULL END) -
    MAX(CASE WHEN EXTRACT(MONTH FROM m1.date_record) = 1 THEN m1.value ELSE NULL END) AS variacao_absoluta
FROM
    public.measure m1
JOIN
    public.measure m2 ON m1.lote_id = m2.lote_id AND m1.id_kpi_mea = m2.id_kpi_mea
JOIN
    public.kpi k ON m1.id_kpi_mea = k.id AND k.name_kpi = 'vaca_mastite'
JOIN
    public.lote l ON m1.lote_id = l.id AND l.name = 'C' AND l.type = 'Lote C'
WHERE
    EXTRACT(YEAR FROM m1.date_record) = 2026
    AND EXTRACT(YEAR FROM m2.date_record) = 2026
GROUP BY
    m1.lote_id, m1.id_kpi_mea;
