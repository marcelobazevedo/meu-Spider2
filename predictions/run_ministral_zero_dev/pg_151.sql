SELECT
    ABS(AVG(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 1 THEN m.value ELSE NULL END) -
         AVG(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 2 THEN m.value ELSE NULL END)) AS variacao_absoluta_media_producao
FROM
    public.measure m
JOIN
    public.kpi k ON m.id_kpi_mea = k.id
JOIN
    public.lote l ON m.lote_id = l.id
WHERE
    k.name_kpi IN ('Producao', 'pro')
    AND l.name = 'Lote A'
    AND EXTRACT(YEAR FROM m.date_record) = 2026
    AND EXTRACT(MONTH FROM m.date_record) IN (1, 2)
GROUP BY
    m.lote_id;
