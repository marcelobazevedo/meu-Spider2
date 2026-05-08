SELECT DISTINCT ON (dc.atributo)
    dc.atributo,
    dc.value AS valor,
    dc.data_ref AS data
FROM dado_complementar dc
ORDER BY dc.atributo, dc.data_ref DESC;