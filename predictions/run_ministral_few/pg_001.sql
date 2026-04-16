SELECT
    table_name AS tabela,
    COUNT(column_name) AS quantidade_colunas
FROM
    information_schema.columns
WHERE
    table_schema = 'public'
GROUP BY
    table_name
ORDER BY
    tabela;
