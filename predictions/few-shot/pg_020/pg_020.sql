SELECT l.name AS lote,
       m.date_record AS data_registro,
       m.value AS valor_ingestao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE f.name = 'Aroeira'
  AND k.name_kpi = 'ingestao'
  AND m.value > 30
ORDER BY m.date_record DESC;