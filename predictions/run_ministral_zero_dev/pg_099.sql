SELECT lote_id AS lote_id, AVG(value / NULLIF(LEADING(value) OVER (PARTITION BY lote_id, id_kpi_mea ORDER BY date_record), 0)) AS fat_pro_ratio
FROM (
    SELECT m1.lote_id, m1.value AS value, m2.value AS leading_value
    FROM public.measure m1
    JOIN public.measure m2 ON m1.lote_id = m2.lote_id AND m1.id_kpi_mea = 2 AND m2.id_kpi_mea = 3
    WHERE m1.id_kpi_mea = 2 AND m2.id_kpi_mea = 3 AND m1.date_record = m2.date_record
) AS combined
GROUP BY lote_id
HAVING COUNT(*) > 0
ORDER BY fat_pro_ratio DESC
LIMIT 1;
