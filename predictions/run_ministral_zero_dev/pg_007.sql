SELECT
    COUNT(*) AS total_lotes,
    COUNT(DISTINCT m.lote_id) AS lotes_com_medicoes
FROM
    public.lote l
LEFT JOIN
    public.measure m ON l.id = m.lote_id;
