SELECT MIN(data_ref) AS first_ref, MAX(data_ref) AS last_ref, COUNT(DISTINCT data_ref) AS distinct_refs FROM public.dado_complementar;
