SELECT (SELECT COUNT(*) FROM public.lote) AS total_lotes_cadastrados, (SELECT COUNT(DISTINCT lote_id) FROM public.measure) AS lotes_com_medicoes;
