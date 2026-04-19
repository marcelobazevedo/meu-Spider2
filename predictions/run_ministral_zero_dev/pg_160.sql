SELECT
    ABS(SUM(CASE WHEN date_record = '2026-02-01' THEN value ELSE 0 END) -
         SUM(CASE WHEN date_record = '2026-01-01' THEN value ELSE 0 END)) AS variacao_absoluta_feed_cost
FROM
    public.measure
JOIN
    public.kpi ON public.measure.id_kpi_mea = public.kpi.id
JOIN
    public.lote ON public.measure.lote_id = public.lote.id
WHERE
    public.kpi.name_kpi = 'Feed Cost'
    AND public.lote.name = 'Lote A';
