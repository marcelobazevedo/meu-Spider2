SELECT
  l.name AS lote,
  AVG(CASE WHEN d.atributo = 'gordura' THEN d.value END)::numeric AS media_gordura,
  AVG(CASE WHEN d.atributo = 'proteina' THEN d.value END)::numeric AS media_proteina
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.dado_complementar d ON d.measure_id = m.id
WHERE f.name = 'Parousia'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name;