SELECT
  l.name AS lote,
  MAX(m.value) - MIN(m.value) AS amplitude
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
GROUP BY l.name
ORDER BY amplitude DESC
LIMIT 1;