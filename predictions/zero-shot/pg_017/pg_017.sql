SELECT 
    dc.atributo,
    AVG(dc.value) AS media_valor
FROM 
    dado_complementar dc
GROUP BY 
    dc.atributo
HAVING 
    AVG(dc.value) > 100;