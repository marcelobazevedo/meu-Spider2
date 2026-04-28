SELECT DISTINCT ON (l.id)
  l.name AS lote,
  m.value AS valor_venda_litro_mais_recente,
  m.date_record AS data_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'venda_litro'
ORDER BY l.id, m.date_record DESC;