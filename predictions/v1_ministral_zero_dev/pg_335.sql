SELECT
    MAX(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 1 AND EXTRACT(YEAR FROM m.date_record) = 2026 THEN m.value END) -
    MAX(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 2 AND EXTRACT(YEAR FROM m.date_record) = 2026 THEN m.value END) AS variacao_absoluta
FROM
    public.measure m
JOIN
    public.lote l ON m.lote_id = l.id
JOIN
    public.kpi k ON m.id_kpi_mea = k.id
WHERE
    l.name = 'B'
    AND k.name_kpi = 'Consumo';
