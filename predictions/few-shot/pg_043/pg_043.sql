SELECT DISTINCT
  l.name AS lote
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.farm f ON f.id = m.farm_id
WHERE f.name = 'Parousia'
  AND m.value <> 0
  AND l.name IN (
    SELECT DISTINCT l2.name
    FROM public.measure m2
    JOIN public.lote l2 ON l2.id = m2.lote_id
    JOIN public.farm f2 ON f2.id = m2.farm_id
    WHERE f2.name = 'Parousia'
  )
ORDER BY l.name;