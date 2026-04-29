SELECT
  l.name AS lote,
  AVG(eh.quality_score)::numeric AS media_qualidade
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
LEFT JOIN LATERAL (
  SELECT (meh.payload->>'quality_score')::numeric AS quality_score
  FROM public.measure_event_history meh
  WHERE meh.measure_id = m.id
  ORDER BY meh.event_at DESC
  LIMIT 1
) eh ON TRUE
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2026-03-01'
  AND eh.quality_score IS NOT NULL
GROUP BY l.name
ORDER BY l.name;