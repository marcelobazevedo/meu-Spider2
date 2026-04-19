SELECT
    MAX(CASE WHEN EXTRACT(MONTH FROM m1.date_record) = 1 THEN m1.value ELSE NULL END) -
    MAX(CASE WHEN EXTRACT(MONTH FROM m2.date_record) = 2 THEN m2.value ELSE NULL END) AS variacao_absoluta_producao
FROM
    public.measure m1
JOIN
    public.measure m2 ON m1.lote_id = m2.lote_id
JOIN
    public.kpi k ON m1.id_kpi_mea = k.id AND k.name_kpi = 'Producao'
WHERE
    m1.lote_id IN (SELECT id FROM public.lote WHERE name = 'E')
    AND m2.lote_id IN (SELECT id FROM public.lote WHERE name = 'E')
    AND EXTRACT(YEAR FROM m1.date_record) = 2026
    AND EXTRACT(YEAR FROM m2.date_record) = 2026;
