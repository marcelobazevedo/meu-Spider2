SELECT
    ABS(SUM(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 1 THEN m.value ELSE 0 END) -
         SUM(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 2 THEN m.value ELSE 0 END)) AS variacao_absoluta_producao
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE l.name = 'B'
  AND k.name_kpi = 'Producao'
  AND EXTRACT(YEAR FROM m.date_record) = 2026
  AND EXTRACT(MONTH FROM m.date_record) IN (1, 2);
