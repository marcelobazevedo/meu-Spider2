SELECT value
FROM public.v_lote_kpi_monthly
WHERE farm_id = (SELECT id FROM public.farm WHERE name = 'Parousia')
AND id_kpi_mea = (SELECT id FROM public.kpi WHERE name_kpi = 'fat')
AND date_trunc('month', date_record) = '2026-02-01'
