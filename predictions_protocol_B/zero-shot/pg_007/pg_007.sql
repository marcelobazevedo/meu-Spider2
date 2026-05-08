SELECT DISTINCT ON (dc.atributo) dc.atributo, dc.data_ref AS data, dc.value AS valor
FROM dado_complementar dc
ORDER BY dc.atributo, dc.data_ref DESC;