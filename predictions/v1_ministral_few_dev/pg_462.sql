SELECT
    m1.value - m2.value AS variacao_absoluta_consumo
FROM
    public.v_lote_kpi_monthly m1
JOIN
    public.v_lote_kpi_monthly m2 ON m1.lote_id = m2.lote_id
JOIN
    public.kpi k ON m1.id_kpi_mea = k.id
WHERE
    k.name_kpi = 'Consumo'
    AND m1.lote_id = (SELECT id FROM public.lote WHERE name = 'Lote N')
    AND m1.date_record = '2026-02-01'
    AND m2.date_record = '2026-01-01';
