SELECT data_ref AS data, value AS preco
FROM public.dado_complementar
WHERE atributo = 'preco'
ORDER BY data_ref;
