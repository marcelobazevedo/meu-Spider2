SELECT value
FROM public.v_lote_kpi_monthly
WHERE id_kpi_mea = (SELECT id FROM public.kpi WHERE name_kpi = 'Feed Cost')
AND farm_id = (SELECT id FROM public.farm WHERE name = 'Parousia')
AND date_record = '2026-02-01'
