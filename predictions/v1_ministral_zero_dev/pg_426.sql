SELECT
    SUM(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 1 AND EXTRACT(YEAR FROM m.date_record) = 2026 THEN m.value ELSE 0 END) AS total_jan,
    SUM(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 2 AND EXTRACT(YEAR FROM m.date_record) = 2026 THEN m.value ELSE 0 END) AS total_feb,
    SUM(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 2 AND EXTRACT(YEAR FROM m.date_record) = 2026 THEN m.value ELSE 0 END) -
    SUM(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 1 AND EXTRACT(YEAR FROM m.date_record) = 2026 THEN m.value ELSE 0 END) AS absolute_variation
FROM public.measure m
JOIN public.kpi k ON m.id_kpi_mea = k.id AND k.name_kpi = 'Feed Cost'
JOIN public.lote l ON m.lote_id = l.id AND l.name = 'E'
