SELECT COUNT(*) AS count
FROM public.measure_event_history
WHERE event_type = 'backfill'
