SELECT lp.profile->>'region' AS region, COUNT(*) AS lot_count FROM public.lote_profile lp GROUP BY lp.profile->>'region' ORDER BY region;
