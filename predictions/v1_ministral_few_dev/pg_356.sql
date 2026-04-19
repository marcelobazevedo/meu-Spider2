SELECT
    ABS(
        (SELECT MIN(m1.value)
         FROM public.measure m1
         JOIN public.kpi k1 ON k1.id = m1.id_kpi_mea
         WHERE k1.name_kpi = 'Producao'
           AND m1.lote_id = (SELECT id FROM public.lote WHERE name = 'Lote C')
           AND EXTRACT(MONTH FROM m1.date_record) = 2
           AND EXTRACT(YEAR FROM m1.date_record) = 2026)
        -
        (SELECT MIN(m2.value)
         FROM public.measure m2
         JOIN public.kpi k2 ON k2.id = m2.id_kpi_mea
         WHERE k2.name_kpi = 'Producao'
           AND m2.lote_id = (SELECT id FROM public.lote WHERE name = 'Lote C')
           AND EXTRACT(MONTH FROM m2.date_record) = 1
           AND EXTRACT(YEAR FROM m2.date_record) = 2026)
    ) AS variacao_absoluta_min_producao
