SELECT lote.name, AVG(m.value) AS avg_consumo
FROM public.measure m
JOIN public.lote ON m.lote_id = public.lote.id
JOIN public.kpi k ON m.id_kpi_mea = k.id AND k.name_kpi = 'Consumo'
GROUP BY lote.id, lote.name
ORDER BY avg_consumo ASC, lote.name ASC
LIMIT 1;
