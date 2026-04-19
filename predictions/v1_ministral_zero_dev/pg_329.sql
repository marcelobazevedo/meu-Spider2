SELECT
    AVG(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 1 AND EXTRACT(YEAR FROM m.date_record) = 2026 THEN m.value END) AS media_janeiro,
    AVG(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 2 AND EXTRACT(YEAR FROM m.date_record) = 2026 THEN m.value END) AS media_fevereiro,
    AVG(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 2 AND EXTRACT(YEAR FROM m.date_record) = 2026 THEN m.value END) -
    AVG(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 1 AND EXTRACT(YEAR FROM m.date_record) = 2026 THEN m.value END) AS variacao_absoluta
FROM
    public.measure m
JOIN
    public.kpi k ON m.id_kpi_mea = k.id AND k.name_kpi = 'Feed Cost'
JOIN
    public.lote l ON m.lote_id = l.id AND l.name = 'B' AND l.type = 'B'
