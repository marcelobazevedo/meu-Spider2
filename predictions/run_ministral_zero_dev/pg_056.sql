SELECT lote.name, AVG(m.value) AS avg_DEL
FROM public.measure m
JOIN public.lote ON m.lote_id = public.lote.id
JOIN public.kpi k ON m.id_kpi_mea = k.id AND k.name_kpi = 'DEL'
GROUP BY lote.id, lote.name
ORDER BY avg_DEL DESC, lote.name ASC;
