SELECT DISTINCT
  l.name AS lote
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE m.date_record = (
  SELECT MAX(date_record)
  FROM public.measure
)
ORDER BY l.name;