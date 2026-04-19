SELECT MIN(data_ref) AS primeira_ref, MAX(data_ref) AS ultima_ref, COUNT(DISTINCT data_ref) AS quantidade_datas_distintas
FROM public.dado_complementar;
