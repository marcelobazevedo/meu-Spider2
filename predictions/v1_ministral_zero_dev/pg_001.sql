SELECT
    c.table_name,
    COUNT(c.column_name) AS num_columns
FROM
    information_schema.columns c
JOIN
    information_schema.tables t ON c.table_schema = t.table_schema AND c.table_name = t.table_name
WHERE
    t.table_schema = 'public'
    AND t.table_type = 'BASE TABLE'
GROUP BY
    c.table_name
ORDER BY
    c.table_name;
