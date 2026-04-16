SELECT
    MIN(data_ref) AS primeira_ref,
    FIRST_VALUE(value) OVER (ORDER BY data_ref) AS primeiro_valor,
    MAX(data_ref) AS ultima_ref,
    LAST_VALUE(value) OVER (ORDER BY data_ref ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) AS ultimo_valor,
    LAST_VALUE(value) OVER (ORDER BY data_ref ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) -
    FIRST_VALUE(value) OVER (ORDER BY data_ref) AS diferenca
FROM public.dado_complementar
WHERE atributo = 'preco'
ORDER BY data_ref
LIMIT 1;
