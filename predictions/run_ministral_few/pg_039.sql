SELECT m.value
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.dado_complementar dc ON dc.id_measure = m.id
WHERE f.name = 'Parousia'
  AND l.name = 'Lote A'
  AND k.name_kpi = 'fat'
ORDER BY m.date_record ASC
LIMIT 1;
