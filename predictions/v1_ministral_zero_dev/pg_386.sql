SELECT
    SUM(CASE WHEN EXTRACT(MONTH FROM m1.date_record) = 1 AND EXTRACT(YEAR FROM m1.date_record) = 2026 THEN m1.value ELSE NULL END) AS janeiro_2026,
    SUM(CASE WHEN EXTRACT(MONTH FROM m2.date_record) = 2 AND EXTRACT(YEAR FROM m2.date_record) = 2026 THEN m2.value ELSE NULL END) AS fevereiro_2026,
    ABS(SUM(CASE WHEN EXTRACT(MONTH FROM m2.date_record) = 2 AND EXTRACT(YEAR FROM m2.date_record) = 2026 THEN m2.value ELSE NULL END) -
        SUM(CASE WHEN EXTRACT(MONTH FROM m1.date_record) = 1 AND EXTRACT(YEAR FROM m1.date_record) = 2026 THEN m1.value ELSE NULL END)) AS variacao_absoluta
FROM public.measure m1
JOIN public.measure m2 ON m1.lote_id = m2.lote_id
JOIN public.kpi k ON m1.id_kpi_mea = k.id AND k.name_kpi = 'Producao'
WHERE m1.lote_id IN (SELECT id FROM public.lote WHERE name = 'D') AND m2.lote_id IN (SELECT id FROM public.lote WHERE name = 'D');
