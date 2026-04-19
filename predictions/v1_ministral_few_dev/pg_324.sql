SELECT
    ABS(
        (SELECT MIN(m1.value)
         FROM public.measure m1
         JOIN public.kpi k1 ON k1.id = m1.id_kpi_mea
         WHERE k1.name_kpi IN ('Producao', 'pro')
           AND m1.lote_id = l.id
           AND m1.date_record >= DATE '2026-01-01'
           AND m1.date_record < DATE '2026-02-01') -
        (SELECT MIN(m2.value)
         FROM public.measure m2
         JOIN public.kpi k2 ON k2.id = m2.id_kpi_mea
         WHERE k2.name_kpi IN ('Producao', 'pro')
           AND m2.lote_id = l.id
           AND m2.date_record >= DATE '2026-02-01'
           AND m2.date_record < DATE '2026-03-01')
    ) AS variacao_absoluta_min_producao
FROM public.lote l
WHERE l.name = 'Lote B';
