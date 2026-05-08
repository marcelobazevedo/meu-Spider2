SELECT DISTINCT l.name AS lote
FROM public.lote l
JOIN public.measure m ON m.lote_id = l.id
WHERE m.value <> 0;