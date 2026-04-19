SELECT data_ref AS data, value AS maior_ccs
FROM public.dado_complementar
WHERE atributo = 'ccs'
ORDER BY value DESC, data_ref DESC
LIMIT 1;
