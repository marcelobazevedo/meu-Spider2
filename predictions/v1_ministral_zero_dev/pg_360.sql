SELECT
    ABS(
        (SELECT MIN(value) FROM public.measure
         WHERE id_kpi_mea = (SELECT id FROM public.kpi WHERE name_kpi = 'DEL')
         AND lote_id = (SELECT id FROM public.lote WHERE name = 'C')
         AND farm_id = m.farm_id
         AND date_record BETWEEN '2026-02-01' AND '2026-02-28') -
        (SELECT MIN(value) FROM public.measure
         WHERE id_kpi_mea = (SELECT id FROM public.kpi WHERE name_kpi = 'DEL')
         AND lote_id = (SELECT id FROM public.lote WHERE name = 'C')
         AND farm_id = m.farm_id
         AND date_record BETWEEN '2026-01-01' AND '2026-01-31')
    ) AS variacao_absoluta_minimo_DEL
