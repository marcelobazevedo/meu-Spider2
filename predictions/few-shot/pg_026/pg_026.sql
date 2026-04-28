SELECT atributo
FROM public.dado_complementar
WHERE value > 0
ORDER BY data_ref DESC
LIMIT 1;