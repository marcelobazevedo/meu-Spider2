SELECT l.id
FROM public.lote_profile lp
JOIN public.lote l ON l.id = lp.lote_id
WHERE lp.profile->>'risk_mastite' = 'true';
