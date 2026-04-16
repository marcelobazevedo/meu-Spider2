SELECT atributo, value FROM public.dado_complementar WHERE data_ref = (SELECT MAX(data_ref) FROM public.dado_complementar);
