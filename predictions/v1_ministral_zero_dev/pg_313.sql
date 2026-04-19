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
    public.kpi k ON m1.id_kpi_mea = k.id AND k.name_kpi = 'vaca_mastite'
WHERE
    m1.lote_id IN (SELECT id FROM public.lote WHERE name = 'Lote A')
    AND m2.lote_id IN (SELECT id FROM public.lote WHERE name = 'Lote A')
    AND EXTRACT(YEAR FROM m1.date_record) = 2026
    AND EXTRACT(YEAR FROM m2.date_record) = 2026
GROUP BY
    m1.lote_id, m1.farm_id, m2.lote_id, m2.farm_id;
