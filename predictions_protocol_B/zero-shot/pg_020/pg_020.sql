SELECT 
    dc.atributo,
    MAX(dc.data_ref) AS ultima_data_registro
FROM 
    dado_complementar dc
GROUP BY 
    dc.atributo;