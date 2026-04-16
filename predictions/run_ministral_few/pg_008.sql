SELECT l.name AS nome_lote, COUNT(m.id) AS quantidade_medicoes, MIN(m.date_record) AS primeira_data, MAX(m.date_record) AS ultima_data
FROM public.lote l
JOIN public.measure m ON m.lote_id = l.id
GROUP BY l.id, l.name
ORDER BY l.name;
