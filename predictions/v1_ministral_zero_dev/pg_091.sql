SELECT
    atributo,
    value AS valor_referencia_anterior,
    LEAD(value) OVER (PARTITION BY atributo ORDER BY data_ref) AS valor_mais_recente,
    LEAD(value) OVER (PARTITION BY atributo ORDER BY data_ref) - value AS diferenca
FROM
    public.dado_complementar
WHERE
    atributo IN ('preco', 'gordura', 'proteina')
ORDER BY
    atributo,
    data_ref DESC;
