SELECT MIN(data_ref) AS first_reference, MAX(data_ref) AS last_reference, COUNT(DISTINCT data_ref) AS distinct_dates FROM public.dado_complementar;
