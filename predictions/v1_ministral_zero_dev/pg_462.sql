SELECT
    ABS(SUM(CASE WHEN EXTRACT(MONTH FROM m1.date_record) = 2 THEN m1.value ELSE NULL END) -
         SUM(CASE WHEN EXTRACT(MONTH FROM m2.date_record) = 1 THEN m2.value ELSE NULL END)) AS variacao_absoluta_consumo
FROM
    public.measure m1
JOIN
    public.measure m2 ON m1.lote_id = m2.lote_id AND m1.id_kpi_mea = m2.id_kpi_mea
JOIN
    public.kpi k ON m1.id_kpi_mea = k.id AND k.name_kpi = 'Consumo'
WHERE
    m1.lote_id = (SELECT id FROM public.lote WHERE name = 'Lote N')
    AND m1.date_record BETWEEN '2026-01-01' AND '2026-02-29'
    AND m2.date_record BETWEEN '2026-01-01' AND '2026-02-29';
