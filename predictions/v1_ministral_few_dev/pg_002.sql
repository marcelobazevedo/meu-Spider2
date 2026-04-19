SELECT
    'farm' AS table_name,
    COUNT(*) AS record_count
FROM public.farm

UNION ALL

SELECT
    'lote' AS table_name,
    COUNT(*) AS record_count
FROM public.lote

UNION ALL

SELECT
    'kpi' AS table_name,
    COUNT(*) AS record_count
FROM public.kpi

UNION ALL

SELECT
    'measure' AS table_name,
    COUNT(*) AS record_count
FROM public.measure

UNION ALL

SELECT
    'dado_complementar' AS table_name,
    COUNT(*) AS record_count
FROM public.dado_complementar;
