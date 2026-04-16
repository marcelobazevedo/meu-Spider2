SELECT COUNT(*) AS count_measurements
FROM public.measure
WHERE date_record = (
    SELECT MAX(date_record)
    FROM public.measure
)
GROUP BY lote_id;
