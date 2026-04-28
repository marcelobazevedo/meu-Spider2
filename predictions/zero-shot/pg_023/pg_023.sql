SELECT DISTINCT ON (dc.atributo) dc.atributo, dc.data_ref, dc.value
FROM dado_complementar dc
ORDER BY dc.atributo, dc.data_ref DESC;