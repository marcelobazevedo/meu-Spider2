SELECT k.name_kpi AS kpi_name, COUNT(m.id) AS record_count
FROM public.kpi k
JOIN public.measure m ON m.id_kpi_mea = k.id
GROUP BY k.name_kpi
HAVING COUNT(m.id) > 0;
