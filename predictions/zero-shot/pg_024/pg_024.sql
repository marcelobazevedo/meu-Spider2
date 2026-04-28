SELECT atributo, MIN(value) AS min_value
FROM dado_complementar
GROUP BY atributo;