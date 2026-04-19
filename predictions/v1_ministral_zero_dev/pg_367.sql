SELECT
    MAX(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 1 THEN m.value ELSE NULL END) AS max_consumo_janeiro,
    MAX(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 2 THEN m.value ELSE NULL END) AS max_consumo_fevereiro,
    MAX(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 2 THEN m.value ELSE NULL END) -
    MAX(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 1 THEN m.value ELSE NULL END) AS variacao_absoluta
FROM
    public.measure m
JOIN
    public.kpi k ON m.id_kpi_mea = k.id AND k.name_kpi = 'Consumo'
JOIN
    public.lote l ON m.lote_id = l.id AND l.name = 'C'
WHERE
    EXTRACT(YEAR FROM m.date_record) = 2026
GROUP BY
    m.lote_id;
