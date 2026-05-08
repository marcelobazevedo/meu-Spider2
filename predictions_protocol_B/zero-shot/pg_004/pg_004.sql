SELECT d.atributo, AVG(d.value) AS media_valor
FROM dado_complementar d
GROUP BY d.atributo;