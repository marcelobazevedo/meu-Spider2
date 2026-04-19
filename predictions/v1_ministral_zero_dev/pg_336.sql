SELECT
    ABS(
        MIN(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 1 THEN m.value END) -
        MIN(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 2 THEN m.value END)
    ) AS variacao_absoluta_minimo_consumo
FROM
    public.measure m
JOIN
    public.kpi k ON m.id_kpi_mea = k.id
JOIN
    public.lote l ON m.lote_id = l.id
WHERE
    k.name_kpi = 'Consumo'
    AND l.name = 'B'
    AND EXTRACT(YEAR FROM m.date_record) = 2026
    AND EXTRACT(MONTH FROM m.date_record) IN (1, 2)
