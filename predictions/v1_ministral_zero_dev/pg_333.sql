SELECT
    AVG(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 1 THEN m.value ELSE NULL END) AS media_janeiro,
    AVG(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 2 THEN m.value ELSE NULL END) AS media_fevereiro,
    AVG(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 2 THEN m.value ELSE NULL END) -
    AVG(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 1 THEN m.value ELSE NULL END) AS variacao_absoluta
FROM
    public.measure m
JOIN
    public.kpi k ON m.id_kpi_mea = k.id AND k.name_kpi = 'Consumo'
JOIN
    public.lote l ON m.lote_id = l.id AND l.name = 'B' AND l.type = 'B'
