SELECT MIN(data_ref) AS primeira_referencia,
       MAX(data_ref) AS ultima_referencia,
       COUNT(DISTINCT data_ref) AS quantidade_datas_distintas
FROM public.dado_complementar;
