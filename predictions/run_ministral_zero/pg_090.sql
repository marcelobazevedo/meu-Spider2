SELECT data_ref AS data, value AS menor_cbt
FROM public.dado_complementar
WHERE atributo = 'cbt'
ORDER BY value ASC, data_ref DESC
LIMIT 1;
