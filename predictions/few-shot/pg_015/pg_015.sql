SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS volume_produzido_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE k.name_kpi = 'Volume Produzido'
ORDER BY l.id, m.date_record DESC;