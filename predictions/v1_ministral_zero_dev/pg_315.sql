SELECT
    MAX(CASE WHEN EXTRACT(MONTH FROM m1.date_record) = 1 AND EXTRACT(YEAR FROM m1.date_record) = 2026 THEN m1.value END) -
    MAX(CASE WHEN EXTRACT(MONTH FROM m2.date_record) = 2 AND EXTRACT(YEAR FROM m2.date_record) = 2026 THEN m2.value END) AS variacao_absoluta
FROM
    public.measure m1
JOIN
    public.measure m2 ON m1.lote_id = m2.lote_id
JOIN
    public.kpi k1 ON m1.id_kpi_mea = k1.id AND k1.name_kpi = 'vaca_mastite'
JOIN
    public.kpi k2 ON m2.id_kpi_mea = k2.id AND k2.name_kpi = 'vaca_mastite'
JOIN
    public.lote l ON m1.lote_id = l.id AND l.name = 'Lote A'
WHERE
    m1.date_record BETWEEN '2026-01-01' AND '2026-01-31'
    AND m2.date_record BETWEEN '2026-02-01' AND '2026-02-29';
