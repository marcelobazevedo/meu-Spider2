SELECT
    lote.id,
    lote.name AS lote,
    m1.value AS producao,
    m2.value AS Feed_Cost,
    m2.value / m1.value AS razao_Feed_Cost_producao
FROM
    public.lote
JOIN
    public.measure m1 ON lote.id = m1.lote_id AND m1.id_kpi_mea = (
        SELECT id FROM public.kpi WHERE name_kpi = 'Producao'
    )
JOIN
    public.measure m2 ON lote.id = m2.lote_id AND m2.id_kpi_mea = (
        SELECT id FROM public.kpi WHERE name_kpi = 'Feed Cost'
    )
WHERE
    m1.date_record = (
        SELECT MAX(date_record)
        FROM public.measure
        WHERE id_kpi_mea IN (
            SELECT id FROM public.kpi WHERE name_kpi IN ('Producao', 'Feed Cost')
        )
    )
    AND m2.date_record = m1.date_record;
