SELECT ABS(
    (SELECT MIN(m1.value)
     FROM public.measure m1
     JOIN public.lote l1 ON l1.id = m1.lote_id
     JOIN public.kpi k1 ON k1.id = m1.id_kpi_mea
     WHERE l1.name = 'Lote A'
       AND k1.name_kpi IN ('Producao', 'pro')
       AND m1.date_record >= DATE '2026-02-01'
       AND m1.date_record < DATE '2026-03-01') -
    (SELECT MIN(m2.value)
     FROM public.measure m2
     JOIN public.lote l2 ON l2.id = m2.lote_id
     JOIN public.kpi k2 ON k2.id = m2.id_kpi_mea
     WHERE l2.name = 'Lote A'
       AND k2.name_kpi IN ('Producao', 'pro')
       AND m2.date_record >= DATE '2026-01-01'
       AND m2.date_record < DATE '2026-02-01')
) AS variacao_absoluta_min_producao;
