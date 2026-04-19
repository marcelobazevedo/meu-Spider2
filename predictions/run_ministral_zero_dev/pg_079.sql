SELECT lote_id, value
FROM public.measure
WHERE date_record = (SELECT MAX(date_record) FROM public.measure)
AND id_kpi_mea IN (SELECT id FROM public.kpi WHERE name_kpi IN ('Producao', 'pro'));
