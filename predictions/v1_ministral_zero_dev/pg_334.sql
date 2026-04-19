SELECT
    SUM(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 1 AND EXTRACT(YEAR FROM m.date_record) = 2026 THEN m.value ELSE 0 END) AS consumo_janeiro,
    SUM(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 2 AND EXTRACT(YEAR FROM m.date_record) = 2026 THEN m.value ELSE 0 END) AS consumo_fevereiro,
    SUM(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 2 AND EXTRACT(YEAR FROM m.date_record) = 2026 THEN m.value ELSE 0 END) -
    SUM(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 1 AND EXTRACT(YEAR FROM m.date_record) = 2026 THEN m.value ELSE 0 END) AS variacao_absoluta
FROM
    public.measure m
JOIN
    public.kpi k ON m.id_kpi_mea = k.id AND k.name_kpi = 'Consumo'
JOIN
    public.lote l ON m.lote_id = l.id AND l.name = 'B' AND l.type = 'B'
