SELECT m.lote_id, m.date_record, m.value
FROM public.measure m
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'DEL'
ORDER BY m.date_record DESC
LIMIT 1;
