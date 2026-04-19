SELECT MIN(date_record) AS primeira_data, MAX(date_record) AS ultima_data, COUNT(DISTINCT date_record) AS quantidade_datas_distintas FROM public.measure;
