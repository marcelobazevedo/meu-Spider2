SELECT
    ABS(SUM(CASE WHEN date_record = '2026-02-01' THEN value ELSE 0 END) -
         SUM(CASE WHEN date_record = '2026-01-01' THEN value ELSE 0 END)) AS variacao_absoluta_vaca_mastite
FROM public.measure
JOIN public.kpi ON measure.id_kpi_mea = kpi.id
JOIN public.lote ON measure.lote_id = lote.id
WHERE kpi.name_kpi = 'vaca_mastite' AND lote.name = 'Lote A'
