SELECT l.id AS lote_id
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'fat'
ORDER BY m.date_record DESC
LIMIT 1
OFFSET 0
JOIN public.dado_complementar dc ON m.id = dc.measure_id
ORDER BY dc.gordura ASC
LIMIT 1;
