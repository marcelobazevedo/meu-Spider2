SELECT (profile->>'region') AS region, COUNT(*) AS count_lotes
FROM public.lote_profile
GROUP BY region;
