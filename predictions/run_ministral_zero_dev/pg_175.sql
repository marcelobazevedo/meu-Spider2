SELECT
    ABS(AVG(CASE WHEN EXTRACT(MONTH FROM date_record) = 2 THEN value ELSE NULL END) -
         AVG(CASE WHEN EXTRACT(MONTH FROM date_record) = 1 THEN value ELSE NULL END)) AS variacao_absoluta_media_vaca_mastite
FROM
    public.measure
JOIN
    public.kpi ON public.measure.id_kpi_mea = public.kpi.id
WHERE
    public.kpi.name_kpi = 'vaca_mastite'
    AND public.measure.lote_id IN (
        SELECT id FROM public.lote WHERE type = 'A'
    )
    AND EXTRACT(YEAR FROM date_record) = 2026;
