SELECT ABS(
    (SELECT SUM(m.value)
     FROM public.measure m
     JOIN public.kpi k ON k.id = m.id_kpi_mea
     WHERE m.lote_id = (SELECT id FROM public.lote WHERE name = 'Lote D')
       AND k.name_kpi = 'vaca_mastite'
       AND EXTRACT(MONTH FROM m.date_record) = 2
       AND EXTRACT(YEAR FROM m.date_record) = 2026)
   -
    (SELECT SUM(m.value)
     FROM public.measure m
     JOIN public.kpi k ON k.id = m.id_kpi_mea
     WHERE m.lote_id = (SELECT id FROM public.lote WHERE name = 'Lote D')
       AND k.name_kpi = 'vaca_mastite'
       AND EXTRACT(MONTH FROM m.date_record) = 1
       AND EXTRACT(YEAR FROM m.date_record) = 2026)
) AS variacao_absoluta;
