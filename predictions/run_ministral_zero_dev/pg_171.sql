SELECT
    ABS(AVG(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 1 THEN m.value ELSE NULL END) -
         AVG(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 2 THEN m.value ELSE NULL END)) AS variacao_absoluta_media_pro
FROM
    public.measure m
JOIN
    public.kpi k ON m.id_kpi_mea = k.id AND k.name_kpi = 'pro'
JOIN
    public.lote l ON m.lote_id = l.id AND l.name = 'Lote A'
WHERE
    EXTRACT(YEAR FROM m.date_record) = 2026;
