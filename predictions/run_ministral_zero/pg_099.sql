SELECT lote_id AS lote_id, AVG(value / NULLIF(LEADING_FAT.value, 0)) AS ratio
FROM (
    SELECT m1.lote_id, m1.value AS protein_value, m2.value AS fat_value
    FROM public.measure m1
    JOIN public.measure m2 ON m1.lote_id = m2.lote_id AND m1.date_record = m2.date_record
    JOIN public.kpi k1 ON m1.id_kpi_mea = k1.id AND k1.name_kpi = 'pro'
    JOIN public.kpi k2 ON m2.id_kpi_mea = k2.id AND k2.name_kpi = 'fat'
    JOIN public.farm f ON m1.farm_id = f.id AND f.name = 'Parousia'
) AS combined
WHERE protein_value IS NOT NULL AND fat_value IS NOT NULL
GROUP BY lote_id
HAVING AVG(value / NULLIF(fat_value, 0)) = (
    SELECT MAX(avg_ratio)
    FROM (
        SELECT AVG(value / NULLIF(fat_value, 0)) AS avg_ratio
        FROM (
            SELECT m1.lote_id, m1.value AS protein_value, m2.value AS fat_value
            FROM public.measure m1
            JOIN public.measure m2 ON m1.lote_id = m2.lote_id AND m1.date_record = m2.date_record
            JOIN public.kpi k1 ON m1.id_kpi_mea = k1.id AND k1.name_kpi = 'pro'
            JOIN public.kpi k2 ON m2.id_kpi_mea = k2.id AND k2.name_kpi = 'fat'
            JOIN public.farm f ON m1.farm_id = f.id AND f.name = 'Parousia'
        ) AS combined
        WHERE protein_value IS NOT NULL
