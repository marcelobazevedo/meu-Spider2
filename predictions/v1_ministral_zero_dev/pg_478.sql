SELECT lote.id
FROM public.lote_profile
JOIN public.lote ON lote_profile.lote_id = lote.id
WHERE lote_profile.profile->>'mastite_risk_flag' = 'true';
