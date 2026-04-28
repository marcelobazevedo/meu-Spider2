SELECT atributo, AVG(value) AS avg_value
FROM dado_complementar
GROUP BY atributo
ORDER BY avg_value DESC;