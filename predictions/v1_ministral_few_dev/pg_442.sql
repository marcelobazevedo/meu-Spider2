SELECT
    ABS(SUM(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 2 THEN m.value ELSE 0 END) -
         SUM(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 1 THEN m.value ELSE 0 END)) AS variacao_absoluta_vaca_mastite
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE l.name = 'Lote E'
  AND k.name_kpi = 'vaca_mastite'
  AND EXTRACT(YEAR FROM m.date_record) = 2026;
