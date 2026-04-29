SELECT
  l.name AS lote,
  AVG(CASE WHEN d.atributo = 'fat' THEN d.value END)::numeric AS media_gordura,
  AVG(CASE WHEN d.atributo = 'pro' THEN d.value END)::numeric AS media_proteina
FROM public.dado_complementar d
JOIN public.farm f ON f.id = d.farm_id
JOIN public.lote l ON l.id = d.lote_id
WHERE f.name = 'Parousia'
  AND d.data_ref >= DATE '2026-02-01'
  AND d.data_ref < DATE '2026-03-01'
GROUP BY l.name
ORDER BY l.name;