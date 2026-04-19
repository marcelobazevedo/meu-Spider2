SELECT ABS(SUM(CASE WHEN m.date_record = '2026-02-01' THEN m.value ELSE 0 END) -
           SUM(CASE WHEN m.date_record = '2026-01-01' THEN m.value ELSE 0 END)) AS variacao_absoluta_preco_leite
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE l.name = 'Lote A'
  AND k.name_kpi = 'preco_leite';
