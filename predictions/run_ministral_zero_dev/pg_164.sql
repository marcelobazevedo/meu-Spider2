SELECT
    ABS(SUM(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 2 THEN m.value ELSE 0 END) -
         SUM(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 1 THEN m.value ELSE 0 END)) AS variacao_absoluta_consumo
FROM
    public.measure m
JOIN
    public.kpi k ON m.id_kpi_mea = k.id
JOIN
    public.lote l ON m.lote_id = l.id
WHERE
    k.name_kpi = 'Consumo'
    AND l.name = 'Lote A'
    AND EXTRACT(YEAR FROM m.date_record) = 2026;
