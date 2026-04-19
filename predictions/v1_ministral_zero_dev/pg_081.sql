SELECT lote_id
FROM public.measure
WHERE id_kpi_mea = (
    SELECT id
    FROM public.kpi
    WHERE name_kpi = 'Feed Cost'
)
AND date_record = (
    SELECT MAX(date_record)
    FROM public.measure
)
GROUP BY lote_id
ORDER BY MAX(value) DESC
LIMIT 1;
