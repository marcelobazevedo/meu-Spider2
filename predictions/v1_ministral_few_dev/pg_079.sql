SELECT l.name AS lote_name, m.value AS producao
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi IN ('Producao', 'pro')
ORDER BY m.date_record DESC
LIMIT 1;
