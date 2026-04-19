SELECT
    ABS(
        (SELECT MIN(value) FROM public.measure
         WHERE id_kpi_mea = (SELECT id FROM public.kpi WHERE name_kpi = 'Consumo')
         AND lote_id = (SELECT id FROM public.lote WHERE name = 'C')
         AND farm_id = (SELECT farm_id FROM public.measure
                        WHERE id_kpi_mea = (SELECT id FROM public.kpi WHERE name_kpi = 'Consumo')
                        AND lote_id = (SELECT id FROM public.lote WHERE name = 'C')
                        AND date_record = '2026-01-01')
         AND date_record = '2026-02-01') -
        (SELECT MIN(value) FROM public.measure
         WHERE id_kpi_mea = (SELECT id FROM public.kpi WHERE name_kpi = 'Consumo')
         AND lote_id = (SELECT id FROM public.lote WHERE name = 'C')
         AND farm_id = (SELECT farm_id FROM public.measure
                        WHERE id_kpi_mea = (SELECT id FROM public.kpi WHERE name_kpi = 'Consumo')
                        AND lote_id = (SELECT id FROM public.lote WHERE name = 'C')
                        AND date_record = '2026-01-01')
         AND date_record = '2026-01-01')
    ) AS variacao_absoluta_minimo_consumo
