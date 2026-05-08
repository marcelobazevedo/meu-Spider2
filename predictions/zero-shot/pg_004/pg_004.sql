SELECT 
    dc.atributo,
    AVG(dc.value) AS valor_medio
FROM 
    dado_complementar dc
GROUP BY 
    dc.atributo
ORDER BY 
    dc.atributo;