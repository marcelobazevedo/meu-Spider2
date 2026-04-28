SELECT DISTINCT ON (dc.atributo) dc.atributo
FROM dado_complementar dc
WHERE dc.value > 0
ORDER BY dc.atributo, dc.data_ref DESC;