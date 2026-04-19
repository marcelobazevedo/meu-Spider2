SELECT
    AVG(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 1 THEN m.value END) AS media_janeiro,
    AVG(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 2 THEN m.value END) AS media_fevereiro,
    AVG(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 2 THEN m.value END) -
    AVG(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 1 THEN m.value END) AS variacao_absoluta
FROM
    public.measure m
JOIN
    public.kpi k ON m.id_kpi_mea = k.id
JOIN
    public.lote l ON m.lote_id = l.id
WHERE
    l.name = 'B'
    AND k.name_kpi IN ('Producao', 'pro')
    AND EXTRACT(YEAR FROM m.date_record) = 2026
GROUP BY
    m.lote_id, m.id_kpi_mea;
