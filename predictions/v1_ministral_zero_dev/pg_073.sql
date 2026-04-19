SELECT ABS(
    (SELECT value FROM public.measure
     JOIN public.kpi ON public.measure.id_kpi_mea = public.kpi.id
     WHERE public.kpi.name_kpi = 'Feed Cost'
     AND public.measure.farm_id = (SELECT id FROM public.farm WHERE name = 'Parousia')
     AND EXTRACT(MONTH FROM public.measure.date_record) = 2
     AND EXTRACT(YEAR FROM public.measure.date_record) = 2026
     LIMIT 1)
    -
    (SELECT value FROM public.measure
     JOIN public.kpi ON public.measure.id_kpi_mea = public.kpi.id
     WHERE public.kpi.name_kpi = 'Feed Cost'
     AND public.measure.farm_id = (SELECT id FROM public.farm WHERE name = 'Parousia')
     AND EXTRACT(MONTH FROM public.measure.date_record) = 1
     AND EXTRACT(YEAR FROM public.measure.date_record) = 2026
     LIMIT 1)
) AS variation_absolute_feed_cost
