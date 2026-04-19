SELECT
    SUM(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 1 AND EXTRACT(YEAR FROM m.date_record) = 2026 THEN m.value ELSE 0 END) AS janeiro_2026,
    SUM(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 2 AND EXTRACT(YEAR FROM m.date_record) = 2026 THEN m.value ELSE 0 END) AS fevereiro_2026,
    SUM(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 2 AND EXTRACT(YEAR FROM m.date_record) = 2026 THEN m.value ELSE 0 END) -
    SUM(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 1 AND EXTRACT(YEAR FROM m.date_record) = 2026 THEN m.value ELSE 0 END) AS variacao_absoluta
FROM public.measure m
JOIN public.kpi k ON m.id_kpi_mea = k.id
JOIN public.lote l ON m.lote_id = l.id
WHERE l.name = 'Lote A'
AND k.name_kpi IN ('Producao', 'pro')
AND EXTRACT(YEAR FROM m.date_record) = 2026
AND EXTRACT(MONTH FROM m.date_record) IN (1, 2);
