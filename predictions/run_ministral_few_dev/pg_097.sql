SELECT l.id AS lote_id, m.value AS producao, k2.value AS feed_cost, (k2.value / m.value) AS razao_feed_cost_producao
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea AND k.name_kpi = 'Producao'
JOIN public.kpi k2 ON k2.id = m.id_kpi_mea AND k2.name_kpi = 'Feed Cost'
WHERE m.date_record = (
    SELECT MAX(date_record)
    FROM public.measure
)
GROUP BY l.id, m.value, k2.value;
