SELECT
  l.name AS lote,
  MIN(m.value) AS menor_valor
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
GROUP BY l.name
ORDER BY menor_valor ASC
LIMIT 1;