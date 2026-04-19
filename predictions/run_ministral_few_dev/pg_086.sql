SELECT data_ref, value AS preco
FROM public.dado_complementar
WHERE atributo = 'preco'
ORDER BY data_ref;
