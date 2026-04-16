SELECT
    (SELECT value FROM public.measure WHERE id_kpi_mea = (SELECT id FROM public.kpi WHERE name_kpi = 'Consumo') AND farm_id = (SELECT id FROM public.farm WHERE name = 'Parousia') AND date_record = '2026-02-01') -
    (SELECT value FROM public.measure WHERE id_kpi_mea = (SELECT id FROM public.kpi WHERE name_kpi = 'Consumo') AND farm_id = (SELECT id FROM public.farm WHERE name = 'Parousia') AND date_record = '2026-01-01') AS variação_absoluta
