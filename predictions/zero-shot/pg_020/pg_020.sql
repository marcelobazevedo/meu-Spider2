SELECT 
    dc.atributo,
    MAX(dc.data_ref) AS ultimo_registro
FROM 
    dado_complementar dc
GROUP BY 
    dc.atributo
ORDER BY 
    dc.atributo;