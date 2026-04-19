SELECT l.name AS lote_name FROM public.lote_profile lp JOIN public.lote l ON l.id = lp.lote_id WHERE (lp.profile->'risk_flags') ? 'mastite' ORDER BY l.name;
