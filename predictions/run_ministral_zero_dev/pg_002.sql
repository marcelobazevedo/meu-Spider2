SELECT COUNT(*) AS count FROM public.farm
UNION ALL
SELECT COUNT(*) FROM public.lote
UNION ALL
SELECT COUNT(*) FROM public.kpi
UNION ALL
SELECT COUNT(*) FROM public.measure
UNION ALL
SELECT COUNT(*) FROM public.dado_complementar;
