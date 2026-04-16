SELECT
    atributo,
    value AS valor_mais_recente,
    LAG(value) OVER (PARTITION BY atributo ORDER BY data_ref) AS valor_referencia_anterior,
    value - LAG(value) OVER (PARTITION BY atributo ORDER BY data_ref) AS diferenca
FROM
    public.dado_complementar
WHERE
    atributo IN ('preco', 'gordura', 'proteina')
ORDER BY
    atributo,
    data_ref DESC;
