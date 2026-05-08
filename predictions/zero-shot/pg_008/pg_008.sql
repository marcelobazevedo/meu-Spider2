SELECT 
    atributo,
    COUNT(DISTINCT data_ref) AS dias_com_registros
FROM 
    dado_complementar
GROUP BY 
    atributo
ORDER BY 
    atributo;