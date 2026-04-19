SELECT
    MIN(data_ref) AS primeira_referencia,
    MIN(value) AS primeiro_valor,
    MAX(data_ref) AS ultima_referencia,
    MAX(value) AS ultimo_valor,
    MAX(value) - MIN(value) AS diferenca
FROM
    public.dado_complementar
WHERE
    atributo = 'preco';
