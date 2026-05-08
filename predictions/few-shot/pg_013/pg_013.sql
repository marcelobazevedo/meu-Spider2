SELECT
  m.date_record AS data,
  COUNT(*) AS quantidade_registros
FROM public.measure m
GROUP BY m.date_record
ORDER BY quantidade_registros DESC
LIMIT 1;