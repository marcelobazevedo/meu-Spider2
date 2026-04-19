SELECT
    ABS(
        (SELECT SUM(m.value)
         FROM public.measure m
         JOIN public.kpi k ON k.id = m.id_kpi_mea
         WHERE m.lote_id = (SELECT id FROM public.lote WHERE name = 'Lote D')
           AND k.name_kpi = 'Producao'
           AND m.date_record >= DATE '2026-02-01'
           AND m.date_record < DATE '2026-03-01')
        -
        (SELECT SUM(m.value)
         FROM public.measure m
         JOIN public.kpi k ON k.id = m.id_kpi_mea
         WHERE m.lote_id = (SELECT id FROM public.lote WHERE name = 'Lote D')
           AND k.name_kpi = 'Producao'
           AND m.date_record >= DATE '2026-01-01'
           AND m.date_record < DATE '2026-02-01')
    ) AS variacao_absoluta_producao
