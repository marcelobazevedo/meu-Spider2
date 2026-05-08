SELECT
  m.id AS medida_id,
  f.name AS fazenda,
  l.name AS lote,
  k.name_kpi AS indicador,
  m.date_record AS data_registro,
  m.value AS valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
ORDER BY m.date_record DESC
LIMIT 10;