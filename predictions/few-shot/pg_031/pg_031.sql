SELECT
  l.name AS lote,
  m.date_record AS data,
  m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
ORDER BY m.value ASC, m.date_record ASC
LIMIT 5;