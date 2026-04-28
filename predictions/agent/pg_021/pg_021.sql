SELECT k.name_kpi, l.name, COUNT(m.id) AS count_records
FROM public.measure m
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
GROUP BY k.name_kpi, l.name
ORDER BY k.name_kpi, l.name;