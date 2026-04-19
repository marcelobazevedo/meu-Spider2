SELECT
    ABS(
        (SELECT MIN(value) FROM public.measure
         WHERE id_kpi_mea = (SELECT id FROM public.kpi WHERE name_kpi = 'fat')
         AND lote_id = (SELECT id FROM public.lote WHERE name = 'D')
         AND farm_id = (SELECT farm_id FROM public.measure
                        WHERE id_kpi_mea = (SELECT id FROM public.kpi WHERE name_kpi = 'fat')
                        AND lote_id = (SELECT id FROM public.lote WHERE name = 'D')
                        AND date_record BETWEEN '2026-01-01' AND '2026-01-31')
         AND date_record BETWEEN '2026-02-01' AND '2026-02-29')
    -
        (SELECT MIN(value) FROM public.measure
         WHERE id_kpi_mea = (SELECT id FROM public.kpi WHERE name_kpi = 'fat')
         AND lote_id = (SELECT id FROM public.lote WHERE name = 'D')
         AND farm_id = (SELECT farm_id FROM public.measure
                        WHERE id_kpi_mea = (SELECT id FROM public.kpi WHERE name_kpi = 'fat')
                        AND lote_id = (SELECT id FROM public.lote WHERE name = 'D')
                        AND date_record BETWEEN '2026-01-01' AND '2026-01-31')
         AND date_record BETWEEN '2026-01-01' AND '2026-01-31')
    ) AS variacao_absoluta_min_fat
