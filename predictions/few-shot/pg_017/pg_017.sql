SELECT DISTINCT ON (d.atributo)
  d.atributo,
  d.data_ref AS data,
  d.value AS valor
FROM public.dado_complementar d
WHERE d.atributo IN ('gordura', 'proteina', 'preco')
ORDER BY d.atributo, d.data_ref DESC;