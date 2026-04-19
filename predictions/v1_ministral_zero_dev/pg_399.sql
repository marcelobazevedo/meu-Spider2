SELECT
    MAX(CASE WHEN EXTRACT(MONTH FROM m1.date_record) = 1 THEN m1.value ELSE NULL END) -
    MAX(CASE WHEN EXTRACT(MONTH FROM m2.date_record) = 2 THEN m2.value ELSE NULL END) AS variacao_absoluta
FROM
    public.measure m1
JOIN
    public.measure m2 ON m1.lote_id = m2.lote_id AND m1.id_kpi_mea = m2.id_kpi_mea
JOIN
    public.kpi k ON m1.id_kpi_mea = k.id AND k.name_kpi = 'Consumo'
JOIN
    public.lote l ON m1.lote_id = l.id AND l.name = 'D'
WHERE
    EXTRACT(YEAR FROM m1.date_record) = 2026
    AND EXTRACT(YEAR FROM m2.date_record) = 2026
    AND m1.date_record BETWEEN '2026-01-01' AND '2026-01-31'
    AND m2.date_record BETWEEN '2026-02-01' AND '2026-02-28';
