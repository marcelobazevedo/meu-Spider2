SELECT AVG(value) FILTER (WHERE date_record = '2026-01-01') -
       AVG(value) FILTER (WHERE date_record = '2026-02-01')
FROM public.measure
WHERE id_kpi_mea = (SELECT id FROM public.kpi WHERE name_kpi = 'DEL')
AND farm_id = (SELECT id FROM public.farm WHERE name = 'Parousia')
