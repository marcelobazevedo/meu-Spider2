SELECT
    ABS(
        (SELECT MIN(value)
         FROM public.measure
         JOIN public.kpi ON public.measure.id_kpi_mea = public.kpi.id
         WHERE public.kpi.name_kpi IN ('Producao', 'pro')
           AND public.measure.lote_id IN (
               SELECT id FROM public.lote WHERE name = 'B')
           AND EXTRACT(MONTH FROM public.measure.date_record) = 2
           AND EXTRACT(YEAR FROM public.measure.date_record) = 2026)
     -
        (SELECT MIN(value)
         FROM public.measure
         JOIN public.kpi ON public.measure.id_kpi_mea = public.kpi.id
         WHERE public.kpi.name_kpi IN ('Producao', 'pro')
           AND public.measure.lote_id IN (
               SELECT id FROM public.lote WHERE name = 'B')
           AND EXTRACT(MONTH FROM public.measure.date_record) = 1
           AND EXTRACT(YEAR FROM public.measure.date_record) = 2026)
    ) AS variacao_absoluta_min_producao
