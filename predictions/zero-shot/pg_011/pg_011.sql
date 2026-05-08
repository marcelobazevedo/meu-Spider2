SELECT 
    dc.atributo,
    SUM(dc.value) AS soma_total
FROM 
    dado_complementar dc
GROUP BY 
    dc.atributo
ORDER BY 
    dc.atributo;