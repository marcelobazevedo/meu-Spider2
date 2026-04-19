SELECT
    ABS(SUM(CASE WHEN EXTRACT(MONTH FROM m1.date_record) = 2 THEN m1.value ELSE 0 END) -
         SUM(CASE WHEN EXTRACT(MONTH FROM m2.date_record) = 1 THEN m2.value ELSE 0 END)) AS variacao_absoluta_vaca_mastite
FROM
    public.measure m1
JOIN
    public.kpi k1 ON m1.id_kpi_mea = k1.id AND k1.name_kpi = 'vaca_mastite'
JOIN
    public.lote l1 ON m1.lote_id = l1.id AND l1.name = 'Lote N'
JOIN
    public.measure m2 ON m2.lote_id = m1.lote_id AND m2.id_kpi_mea = m1.id_kpi_mea
JOIN
    public.kpi k2 ON m2.id_kpi_mea = k2.id AND k2.name_kpi = 'vaca_mastite'
WHERE
    EXTRACT(YEAR FROM m1.date_record) = 2026
    AND EXTRACT(YEAR FROM m2.date_record) = 2026
GROUP BY
    m1.lote_id, m1.id_kpi_mea;
