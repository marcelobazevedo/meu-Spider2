SELECT lote_id AS lote_id, AVG(value / NULLIF(prod_value, 0)) AS media_razao
FROM (
    SELECT m1.lote_id, m1.value AS prod_value, m2.value AS cons_value
    FROM public.measure m1
    JOIN public.measure m2 ON m1.lote_id = m2.lote_id AND m1.date_record = m2.date_record
    JOIN public.kpi k1 ON m1.id_kpi_mea = k1.id AND k1.name_kpi = 'Producao'
    JOIN public.kpi k2 ON m2.id_kpi_mea = k2.id AND k2.name_kpi = 'Consumo'
    JOIN public.farm f ON m1.farm_id = f.id AND f.name = 'Parousia'
) AS combined
WHERE cons_value IS NOT NULL AND prod_value IS NOT NULL
GROUP BY lote_id
ORDER BY media_razao DESC
LIMIT 1;
