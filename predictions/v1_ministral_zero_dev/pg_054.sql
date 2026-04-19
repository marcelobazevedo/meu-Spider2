SELECT lote.name
FROM public.measure m
JOIN public.lote ON m.lote_id = public.lote.id
JOIN public.kpi k ON m.id_kpi_mea = k.id
WHERE k.name_kpi = 'Feed Cost'
GROUP BY lote.id, lote.name
ORDER BY AVG(m.value) ASC, lote.name ASC
LIMIT 1;
