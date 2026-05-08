SELECT 
    dc.atributo,
    COUNT(*) AS total_registros
FROM 
    dado_complementar dc
WHERE 
    dc.data_ref >= '2026-01-01'::date
    AND dc.data_ref < '2027-01-01'::date
GROUP BY 
    dc.atributo
ORDER BY 
    dc.atributo;