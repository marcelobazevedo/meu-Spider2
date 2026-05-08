SELECT 
    dc.atributo,
    MIN(dc.data_ref) AS primeiro_dia_registro
FROM 
    dado_complementar dc
GROUP BY 
    dc.atributo;