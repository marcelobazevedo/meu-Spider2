SELECT ABS(
    (SELECT MIN(m.value)
     FROM public.measure m
     JOIN public.lote l ON l.id = m.lote_id
     JOIN public.kpi k ON k.id = m.id_kpi_mea
     WHERE l.name = 'B'
       AND k.name_kpi IN ('Producao', 'pro')
       AND EXTRACT(MONTH FROM m.date_record) = 2
       AND EXTRACT(YEAR FROM m.date_record) = 2026)
   -
    (SELECT MIN(m.value)
     FROM public.measure m
     JOIN public.lote l ON l.id = m.lote_id
     JOIN public.kpi k ON k.id = m.id_kpi_mea
     WHERE l.name = 'B'
       AND k.name_kpi IN ('Producao', 'pro')
       AND EXTRACT(MONTH FROM m.date_record) = 1
       AND EXTRACT(YEAR FROM m.date_record) = 2026)
) AS variacao_absoluta_min_producao;
