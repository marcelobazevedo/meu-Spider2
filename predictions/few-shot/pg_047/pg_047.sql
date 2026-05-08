SELECT
  l.name AS lote,
  PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY m.value) AS mediana_valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
GROUP BY l.name
ORDER BY l.name;