SELECT l.id
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'vaca_mastite'
  AND m.value > 0
ORDER BY m.date_record DESC
LIMIT 1
JOIN public.measure m2 ON m2.lote_id = l.id
WHERE m2.date_record = (
    SELECT MAX(date_record)
    FROM public.measure
    WHERE id_kpi_mea IN (
        SELECT id
        FROM public.kpi
        WHERE name_kpi = 'vaca_mastite'
    )
) AND m2.value > 0;
