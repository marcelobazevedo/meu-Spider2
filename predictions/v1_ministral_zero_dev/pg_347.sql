SELECT
    MAX(CASE WHEN EXTRACT(MONTH FROM m1.date_record) = 1 AND EXTRACT(YEAR FROM m1.date_record) = 2026 THEN m1.value END) -
    MAX(CASE WHEN EXTRACT(MONTH FROM m2.date_record) = 2 AND EXTRACT(YEAR FROM m2.date_record) = 2026 THEN m2.value END) AS vaca_mastite
FROM
    public.measure m1
JOIN
    public.kpi k1 ON m1.id_kpi_mea = k1.id AND k1.name_kpi = 'vaca_mastite'
JOIN
    public.lote l1 ON m1.lote_id = l1.id AND l1.name = 'B'
JOIN
    public.measure m2
    ON m2.id_kpi_mea = m1.id_kpi_mea AND m2.lote_id = m1.lote_id
JOIN
    public.kpi k2 ON m2.id_kpi_mea = k2.id AND k2.name_kpi = 'vaca_mastite'
WHERE
    EXTRACT(YEAR FROM m1.date_record) = 2026 AND EXTRACT(MONTH FROM m1.date_record) = 1
    AND EXTRACT(YEAR FROM m2.date_record) = 2026 AND EXTRACT(MONTH FROM m2.date_record) = 2;
