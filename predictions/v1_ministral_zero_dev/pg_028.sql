SELECT
    m1.date_record AS data_atual,
    m1.value AS valor_atual,
    m2.date_record AS data_anterior,
    m2.value AS valor_anterior,
    (m1.value - m2.value) AS variacao_absoluta
FROM
    public.measure m1
JOIN
    public.measure m2 ON m1.lote_id = m2.lote_id AND m1.farm_id = m2.farm_id AND m1.id_kpi_mea = m2.id_kpi_mea
JOIN
    public.kpi k ON m1.id_kpi_mea = k.id AND k.name_kpi = 'Animais'
JOIN
    public.lote l ON m1.lote_id = l.id AND l.name = 'Lote D'
JOIN
    public.farm f ON m1.farm_id = f.id AND f.name = 'Parousia'
WHERE
    m1.date_record = (
        SELECT MAX(date_record)
        FROM public.measure
        WHERE lote_id = m1.lote_id AND farm_id = m1.farm_id AND id_kpi_mea = m1.id_kpi_mea
    )
    AND m2.date_record = (
        SELECT MAX(date_record)
        FROM public.measure
        WHERE lote_id = m1.lote_id AND farm_id = m1.farm_id AND id_kpi_mea = m1.id_kpi_mea AND date_record < m1.date_record
    );
