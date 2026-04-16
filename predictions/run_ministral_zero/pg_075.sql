SELECT
    (m2.value - m1.value) / m1.value * 100 AS variacao_percentual
FROM
    public.measure m1
JOIN
    public.measure m2 ON m1.farm_id = m2.farm_id AND m1.id_kpi_mea = m2.id_kpi_mea
JOIN
    public.kpi k ON m1.id_kpi_mea = k.id
JOIN
    public.farm f ON m1.farm_id = f.id
WHERE
    f.name = 'Parousia'
    AND k.name_kpi IN ('Producao', 'pro')
    AND m1.date_record = '2026-01-01'
    AND m2.date_record = '2026-02-01'
