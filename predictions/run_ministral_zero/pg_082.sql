SELECT lote_id
FROM public.measure
WHERE id_kpi_mea IN (
    SELECT id
    FROM public.kpi
    WHERE name_kpi = 'fat'
)
AND date_record = (
    SELECT MAX(date_record)
    FROM public.measure
)
GROUP BY lote_id
ORDER BY MIN(value) ASC
LIMIT 1;
