SELECT 
    atributo,
    COUNT(*) AS quantidade_registros
FROM 
    dado_complementar
GROUP BY 
    atributo
ORDER BY 
    atributo;