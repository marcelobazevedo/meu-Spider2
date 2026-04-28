SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS volume_produzido,
  m.date_record AS data
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'Volume'
ORDER BY l.id, m.date_record DESC;