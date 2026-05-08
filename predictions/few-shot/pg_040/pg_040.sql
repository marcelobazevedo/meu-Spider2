SELECT
  l.name AS lote,
  MAX(m.value) AS valor_maximo,
  MIN(m.value) AS valor_minimo
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
GROUP BY l.name
ORDER BY l.name;