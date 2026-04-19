SELECT
    ABS(
        MAX(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 2 THEN m.value END) -
        MAX(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 1 THEN m.value END)
    ) AS variacao_absoluta_minimo_DEL
FROM
    public.measure m
JOIN
    public.kpi k ON m.id_kpi_mea = k.id AND k.name_kpi = 'DEL'
JOIN
    public.lote l ON m.lote_id = l.id AND l.name = 'Lote A'
WHERE
    EXTRACT(YEAR FROM m.date_record) = 2026
GROUP BY
    m.lote_id, m.id_kpi_mea;
