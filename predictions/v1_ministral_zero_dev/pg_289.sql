SELECT
    AVG(CASE WHEN EXTRACT(MONTH FROM m1.date_record) = 1 THEN m1.value ELSE NULL END) AS media_janeiro,
    AVG(CASE WHEN EXTRACT(MONTH FROM m2.date_record) = 2 THEN m2.value ELSE NULL END) AS media_fevereiro,
    AVG(CASE WHEN EXTRACT(MONTH FROM m2.date_record) = 2 THEN m2.value ELSE NULL END) -
    AVG(CASE WHEN EXTRACT(MONTH FROM m1.date_record) = 1 THEN m1.value ELSE NULL END) AS variacao_absoluta
FROM
    public.measure m1
JOIN
    public.measure m2 ON m1.lote_id = m2.lote_id AND m1.farm_id = m2.farm_id
JOIN
    public.kpi k ON m1.id_kpi_mea = k.id AND k.name_kpi = 'Producao'
WHERE
    m1.date_record BETWEEN '2026-01-01' AND '2026-01-31'
    AND m2.date_record BETWEEN '2026-02-01' AND '2026-02-28'
    AND m1.lote_id IN (SELECT id FROM public.lote WHERE name = 'Lote A')
GROUP BY
    m1.lote_id, m1.farm_id
ORDER BY
    m1.lote_id, m1.farm_id
LIMIT 1;
