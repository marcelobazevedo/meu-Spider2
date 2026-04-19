SELECT m.value
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote C'
  AND k.name_kpi IN ('Producao', 'pro')
ORDER BY m.value DESC
LIMIT 1;
