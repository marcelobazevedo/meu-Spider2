SELECT l.name, m.date_record, m.value
FROM public.measure m
JOIN public.kpi k ON m.id_kpi_mea = k.id
JOIN public.lote l ON m.lote_id = l.id
JOIN public.farm f ON m.farm_id = f.id
WHERE f.name = 'Parousia' AND l.type = 'E' AND k.name_kpi = 'Sobras'
ORDER
