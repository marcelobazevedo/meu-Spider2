SELECT AVG(quality_score) FROM public.v_measure_enriched 
JOIN public.kpi ON v_measure_enriched.id_kpi_mea = kpi.id 
JOIN public.lote ON v_measure_enriched.lote_id = lote.id 
WHERE kpi
