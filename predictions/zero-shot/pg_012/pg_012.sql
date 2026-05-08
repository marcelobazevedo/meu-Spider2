SELECT DISTINCT dc.atributo
FROM dado_complementar dc
WHERE dc.data_ref = (
    SELECT MAX(data_ref)
    FROM dado_complementar
)
ORDER BY dc.atributo;