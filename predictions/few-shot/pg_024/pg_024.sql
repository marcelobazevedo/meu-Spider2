SELECT atributo,
       MIN(value) AS menor_valor_registrado
FROM public.dado_complementar
GROUP BY atributo;