SELECT lote_id AS lote_id, AVG(value / NULLIF(LEADING(value) OVER (PARTITION BY lote_id ORDER BY date_record), 0)) AS media_razao
FROM (
    SELECT m1.lote_id, m1.value AS Feed_Cost, m2.value AS Producao
    FROM public.measure m1
    JOIN public.measure m2 ON m1.lote_id = m2.lote_id AND m1.date_record = m2.date_record
    JOIN public.kpi k1 ON m1.id_kpi_mea = k1.id AND k1.name_kpi = 'Feed Cost'
    JOIN public.kpi k2 ON m2.id_kpi_mea = k2.id AND k2.name_kpi = 'Producao'
) AS combined
GROUP BY lote_id
HAVING COUNT(*) > 0
ORDER BY media_razao ASC
LIMIT 1;
