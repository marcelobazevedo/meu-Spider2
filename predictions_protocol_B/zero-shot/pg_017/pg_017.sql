SELECT dc.atributo
FROM dado_complementar dc
GROUP BY dc.atributo
HAVING AVG(dc.value) > 100;