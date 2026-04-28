SELECT atributo, COUNT(*) AS quantidade_registros
FROM public.dado_complementar
GROUP BY atributo;