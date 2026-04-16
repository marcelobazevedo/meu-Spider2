SELECT
    ABS(SUM(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 2 AND EXTRACT(YEAR FROM m.date_record) = 2026 THEN m.value ELSE 0 END) -
        SUM(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 1 AND EXTRACT(YEAR FROM m.date_record) = 2026 THEN m.value ELSE 0 END)) AS variação_absoluta
FROM
    public.measure m
JOIN
    public.farm f ON m.farm_id = f.id
WHERE
    f.name = 'Parousia'
    AND m.id_kpi_mea IN (
        SELECT id FROM public.kpi WHERE name_kpi IN ('Producao', 'pro')
    );
