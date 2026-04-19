SELECT k.name_kpi AS kpi_name, COUNT(m.id) AS record_count
FROM public.measure m
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE k.type_measure = 'measurement'
GROUP BY k.name_kpi;
