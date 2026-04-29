SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.date_record AS data,
  m.value AS valor_vaca_mastite
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'vaca_mastite'
ORDER BY l.id, m.date_record DESC;