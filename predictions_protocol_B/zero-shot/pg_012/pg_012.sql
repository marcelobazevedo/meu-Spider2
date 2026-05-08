SELECT d.atributo, MAX(d.data_ref) AS data_ref
FROM dado_complementar d
GROUP BY d.atributo;