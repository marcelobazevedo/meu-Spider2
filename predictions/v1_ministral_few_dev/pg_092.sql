SELECT
    AVG(value) AS media_anual_preco
FROM
    public.dado_complementar
WHERE
    atributo = 'preco'
    AND EXTRACT(YEAR FROM data_ref) = EXTRACT(YEAR FROM CURRENT_DATE);
