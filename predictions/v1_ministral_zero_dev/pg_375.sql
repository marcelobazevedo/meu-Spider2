SELECT
    MAX(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 1 AND EXTRACT(YEAR FROM m.date_record) = 2026 THEN m.value END) -
    MAX(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 2 AND EXTRACT(YEAR FROM m.date_record) = 2026 THEN m.value END) AS variacao_absoluta_pro
FROM
    public.measure m
JOIN
    public.kpi k ON m.id_kpi_mea = k.id
JOIN
    public.lote l ON m.lote_id = l.id
WHERE
    l.name = 'C'
    AND k.name_kpi = 'pro'
    AND EXTRACT(YEAR FROM m.date_record) = 2026
    AND EXTRACT(MONTH FROM m.date_record) IN (1, 2);
