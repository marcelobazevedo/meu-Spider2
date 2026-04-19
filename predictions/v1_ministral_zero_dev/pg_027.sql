SELECT
    m1.date_record AS data_atual,
    m1.value AS valor_atual,
    m2.date_record AS data_anterior,
    m2.value AS valor_anterior,
    ABS(m1.value - m2.value) AS variacao_absoluta
FROM
    public.measure m1
JOIN
    public.measure m2 ON m1.lote_id = m2.lote_id AND m1.farm_id = m2.farm_id
JOIN
    public.kpi k ON m1.id_kpi_mea = k.id AND k.name_kpi = 'vaca_mastite'
JOIN
    public.lote l ON m1.lote_id = l.id AND l.name = 'D'
JOIN
    public.farm f ON m1.farm_id = f.id AND f.name = 'Parousia'
WHERE
    m1.date_record = (
        SELECT MAX(date_record)
        FROM public.measure
        WHERE id_kpi_mea = k.id AND lote_id = l.id AND farm_id = f.id
    )
    AND m2.date_record = (
        SELECT MAX(date_record)
        FROM public.measure
        WHERE id_kpi_mea = k.id AND lote_id = l.id AND farm_id = f.id
        AND date_record < m1.date_record
    );
