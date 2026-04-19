SELECT
    c.table_name,
    COUNT(c.column_name) AS quantidade_colunas
FROM
    information_schema.columns c
WHERE
    c.table_schema = 'public'
GROUP BY
    c.table_name
ORDER BY
    c.table_name;
