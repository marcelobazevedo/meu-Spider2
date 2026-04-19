SELECT lote.name, AVG(m.value) AS media_producao
FROM public.measure m
JOIN public.lote ON m.lote_id = public.lote.id
JOIN public.kpi ON m.id_kpi_mea = public.kpi.id
WHERE public.kpi.name_kpi IN ('Producao', 'pro')
GROUP BY lote.id, lote.name
ORDER BY media_producao DESC, lote.name ASC
LIMIT 1;
