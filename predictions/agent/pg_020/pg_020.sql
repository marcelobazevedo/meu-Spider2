SELECT
  l.name AS lote,
  AVG(eh.quality_score) AS media_quality_score
FROM measure m
JOIN farm f ON f.id = m.farm_id
JOIN lote l ON l.id = m.lote_id
JOIN kpi k ON k.id = m.id_kpi_mea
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
GROUP BY l.name
ORDER BY media_quality_score DESC;