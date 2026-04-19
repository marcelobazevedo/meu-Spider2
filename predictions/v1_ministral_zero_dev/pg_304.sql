SELECT
    ABS(
        MIN(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 2 THEN m.value END) -
        MIN(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 1 THEN m.value END)
    ) AS variacao_absoluta_minimo_consumo
FROM
    public.measure m
JOIN
    public.kpi k ON m.id_kpi_mea = k.id
WHERE
    k.name_kpi = 'Consumo'
    AND m.lote_id IN (SELECT id FROM public.lote WHERE name = 'Lote A')
    AND EXTRACT(YEAR FROM m.date_record) = 2026;
