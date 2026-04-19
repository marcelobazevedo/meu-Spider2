SELECT value AS gordura, value AS proteina, value AS ccs, value AS cbt, value AS preco
FROM public.dado_complementar
WHERE atributo IN ('gordura', 'proteina', 'ccs', 'cbt', 'preco')
AND data_ref = (SELECT MAX(data_ref) FROM public.dado_complementar)
