SELECT
  m.date_record AS data,
  COUNT(*) AS quantidade_registros
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
GROUP BY m.date_record
ORDER BY quantidade_registros DESC
LIMIT 1;