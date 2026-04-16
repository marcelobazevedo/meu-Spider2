SELECT COUNT(*) AS quantidade FROM public.farm
UNION ALL
SELECT COUNT(*) AS quantidade FROM public.lote
UNION ALL
SELECT COUNT(*) AS quantidade FROM public.kpi
UNION ALL
SELECT COUNT(*) AS quantidade FROM public.measure
UNION ALL
SELECT COUNT(*) AS quantidade FROM public.dado_complementar;
