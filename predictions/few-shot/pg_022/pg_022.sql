SELECT atributo, AVG(value) AS media_valor
FROM public.dado_complementar
GROUP BY atributo;