SELECT 
    dc.atributo,
    MAX(dc.value) AS valor_maximo,
    MIN(dc.value) AS valor_minimo
FROM 
    dado_complementar dc
GROUP BY 
    dc.atributo
ORDER BY 
    dc.atributo;