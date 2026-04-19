SELECT l.id AS lote_id
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.dado_complementar dc ON dc.lote_id = l.id AND dc.name = 'gordura'
WHERE k.name_kpi = 'fat'
  AND m.date_record = (SELECT MAX(date_record) FROM public.measure)
GROUP BY l.id
ORDER BY dc.value ASC
LIMIT 1;
