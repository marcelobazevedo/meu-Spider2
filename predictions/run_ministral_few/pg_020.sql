SELECT l.name AS nome_lote, m.date_record AS data_registro, m.value AS valor_media_producao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND l.name = 'Lote N'
  AND k.name_kpi IN ('Producao', 'pro')
ORDER BY m.date_record DESC
LIMIT 1;
