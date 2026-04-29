SELECT DISTINCT ON (dc.atributo) dc.atributo, dc.data_ref, dc.value
FROM dado_complementar dc
WHERE dc.atributo IN ('gordura', 'proteina', 'preco')
ORDER BY dc.atributo, dc.data_ref DESC;