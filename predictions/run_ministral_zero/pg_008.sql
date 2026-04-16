SELECT
    l.name AS nome_do_lote,
    COUNT(m.id) AS quantidade_de_medicoes,
    MIN(m.date_record) AS primeira_data_registrada,
    MAX(m.date_record) AS ultima_data_registrada
FROM
    public.lote l
JOIN
    public.measure m ON l.id = m.lote_id
GROUP BY
    l.id, l.name
ORDER BY
    l.name;
