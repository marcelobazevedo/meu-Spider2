SELECT
    ABS(AVG(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 1 THEN m.value END) -
         AVG(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 2 THEN m.value END)) AS variacao_absoluta_media_preco_leite
FROM
    public.measure m
JOIN
    public.kpi k ON m.id_kpi_mea = k.id
JOIN
    public.lote l ON m.lote_id = l.id
WHERE
    l.name = 'Lote A'
    AND k.name_kpi = 'preco_leite'
    AND EXTRACT(YEAR FROM m.date_record) = 2026
GROUP BY
    m.lote_id, m.id_kpi_mea;
