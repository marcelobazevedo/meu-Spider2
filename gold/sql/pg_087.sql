SELECT ROUND(AVG(value)::numeric, 4) AS avg_preco FROM public.dado_complementar WHERE atributo = 'preco';
