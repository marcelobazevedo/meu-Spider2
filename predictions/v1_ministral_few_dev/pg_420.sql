SELECT ABS(
    (SELECT MIN(m1.value)
     FROM public.measure m1
     JOIN public.lote l1 ON l1.id = m1.lote_id
     JOIN public.kpi k1 ON k1.id = m1.id_kpi_mea
     WHERE l1.name = 'Lote E'
       AND k1.name_kpi IN ('Producao', 'pro')
       AND EXTRACT(MONTH FROM m1.date_record) = 2
       AND EXTRACT(YEAR FROM m1.date_record) = 2026)
   -
    (SELECT MIN(m2.value)
     FROM public.measure m2
     JOIN public.lote l2 ON l2.id = m2.lote_id
     JOIN public.kpi k2 ON k2.id = m2.id_kpi_mea
     WHERE l2.name = 'Lote E'
       AND k2.name_kpi IN ('Producao', 'pro')
       AND EXTRACT(MONTH FROM m2.date_record) = 1
       AND EXTRACT(YEAR FROM m2.date_record) = 2026)
) AS variacao_absoluta_min_producao;
