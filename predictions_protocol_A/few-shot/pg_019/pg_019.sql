SELECT
  l.name AS lote,
  SUM(m.value) AS resultado_economico
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'IoFC'
  AND m.date_record >= DATE '2026-01-01'
  AND m.date_record < DATE '2027-01-01'
GROUP BY l.name
ORDER BY resultado_economico DESC
LIMIT 1;