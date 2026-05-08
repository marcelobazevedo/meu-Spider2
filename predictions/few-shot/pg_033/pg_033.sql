SELECT
  l.name AS lote,
  COUNT(DISTINCT m.date_record) AS dias_com_registro
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
GROUP BY l.name
ORDER BY l.name;