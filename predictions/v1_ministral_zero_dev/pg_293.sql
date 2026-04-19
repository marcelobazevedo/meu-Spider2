SELECT
    AVG(CASE WHEN EXTRACT(MONTH FROM m1.date_record) = 1 AND EXTRACT(YEAR FROM m1.date_record) = 2026 THEN m1.value END) -
    AVG(CASE WHEN EXTRACT(MONTH FROM m2.date_record) = 2 AND EXTRACT(YEAR FROM m2.date_record) = 2026 THEN m2.value END) AS variacao_absoluta_media_del
FROM
    public.measure m1
JOIN
    public.measure m2 ON m1.lote_id = m2.lote_id AND m1.id_kpi_mea = m2.id_kpi_mea
JOIN
    public.kpi k ON m1.id_kpi_mea = k.id AND k.name_kpi = 'DEL'
JOIN
    public.lote l ON m1.lote_id = l.id AND l.name = 'Lote A'
