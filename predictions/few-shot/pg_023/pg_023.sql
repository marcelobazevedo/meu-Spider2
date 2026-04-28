SELECT atributo,
       MAX(value) AS maior_valor_registrado
FROM public.dado_complementar
GROUP BY atributo;