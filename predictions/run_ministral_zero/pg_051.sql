SELECT lote.name
FROM public.measure m
JOIN public.lote lote ON m.lote_id = lote.id
JOIN public.kpi kpi ON m.id_kpi_mea = kpi.id
WHERE kpi.name_kpi = 'Consumo'
GROUP BY lote.id, lote.name
ORDER BY AVG(m.value) ASC, lote.name ASC
LIMIT 1;
