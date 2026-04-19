SELECT
    ABS(SUM(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 2 AND EXTRACT(YEAR FROM m.date_record) = 2026 THEN m.value ELSE NULL END) -
        SUM(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 1 AND EXTRACT(YEAR FROM m.date_record) = 2026 THEN m.value ELSE NULL END)) AS variacao_absoluta_fat
FROM
    public.measure m
JOIN
    public.kpi k ON m.id_kpi_mea = k.id
WHERE
    k.name_kpi = 'fat'
    AND m.lote_id IN (SELECT id FROM public.lote WHERE name = 'B')
